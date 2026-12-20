from typing import Any
import logging

_LOGGER = logging.getLogger(__name__)

plain_to_status: dict[str, str] = {
    "pd": "pdStatus",
    "mppt": "mpptStatus",
    "bms_emsStatus": "emsStatus",
    "bms_bmsStatus": "bmsStatus",
    "bms_bmsInfo": "bmsInfo",
    "inv": "invStatus",
    "bms_slave": "bmsSlaveStatus",
    "bms_slave_bmsSlaveStatus_1": "bmsSlaveStatus_1",
    "bms_slave_bmsSlaveStatus_2": "bmsSlaveStatus_2",
}

status_to_plain = dict((v, k) for (k, v) in plain_to_status.items())

# The BKW3 HTTP quota endpoint uses group-field names while MQTT sends
# nested groups. Keep these quota names separate from the typeCode aliases
# in plain_to_status; both are handled by the existing to_plain bridge.
quota_hyphen_groups = frozenset({
    "sysEnergyStreamReport",
    "bpBackupConfig",
    "powerParameterConfig",
    "devSwitch",
})


def to_plain(raw_data: dict[str, Any]) -> dict[str, Any]:
    new_params = {}
    prefix = ""
    if "typeCode" in raw_data:
        prefix1 = status_to_plain.get(raw_data["typeCode"], "unknown_" + raw_data["typeCode"])
        prefix += f"{prefix1}."
    elif "cmdFunc" in raw_data and "cmdId" in raw_data:
        prefix += f"{raw_data['cmdFunc']}_{raw_data['cmdId']}."
    else:
        prefix += ""

    if isinstance(raw_data.get("param"), dict):
        for k, v in raw_data["param"].items():
            new_params[f"{prefix}{k}"] = v

    if isinstance(raw_data.get("params"), dict):
        for k, v in raw_data["params"].items():
            new_params[f"{prefix}{k}"] = v

    for k, v in raw_data.items():
        if k != "param" and k != "params":
            new_params[f"{prefix}{k}"] = v

    # Normalize all the public quota representations in the same bridge.
    # An accumulated diagnostic can contain different timestamps for
    # group-field, group.field and group: {field: ...} values.
    nested_groups = {k for k, v in new_params.items() if isinstance(v, dict)}
    new_params2 = {}

    # HTTP hyphen keys are the lowest priority, preserving unrelated names.
    for key, value in new_params.items():
        if "-" not in key:
            continue
        group, field = key.split("-", 1)
        if group in quota_hyphen_groups or group in nested_groups:
            new_params2[f"{group}.{field}"] = value

    # Canonical dotted keys override hyphenated values.
    for key, value in new_params.items():
        if "-" in key and key.split("-", 1)[0] in quota_hyphen_groups | nested_groups:
            continue
        new_params2[key] = value

    # Structured MQTT data has the highest priority.
    def flatten(prefix: str, values: dict[str, Any]) -> None:
        for key, value in values.items():
            name = f"{prefix}.{key}"
            if isinstance(value, dict):
                flatten(name, value)
            else:
                new_params2[name] = value

    for key in nested_groups:
        flatten(key, new_params[key])

    result = {"params": new_params2, "raw_data": raw_data}
    _LOGGER.debug(str(result))
    return result
