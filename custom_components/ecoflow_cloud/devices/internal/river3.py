from __future__ import annotations

from homeassistant.components.select import SelectEntity
from homeassistant.components.switch import SwitchEntity
from homeassistant.components.number import NumberEntity
from custom_components.ecoflow_cloud.entities import BaseSensorEntity
from homeassistant.components.sensor import SensorEntity
from custom_components.ecoflow_cloud.devices.data_holder import PreparedData
from custom_components.ecoflow_cloud.api.message import Message
from custom_components.ecoflow_cloud.api.message import PrivateAPIMessageProtocol
import base64
import logging
import time
from typing import Any, override

from google.protobuf.json_format import MessageToDict
from homeassistant.helpers.entity import EntityCategory  # pyright: ignore[reportMissingImports]

from custom_components.ecoflow_cloud.api import EcoflowApiClient
from custom_components.ecoflow_cloud.devices import BaseInternalDevice, const
from custom_components.ecoflow_cloud.devices.internal.proto import (
    ef_river3_pb2 as ef_river3_pb2,
)

from custom_components.ecoflow_cloud.number import (
    BatteryBackupLevel,
    ChargingPowerEntity,
    MaxBatteryLevelEntity,
    MinBatteryLevelEntity,
)
from custom_components.ecoflow_cloud.select import (
    DictSelectEntity,
    TimeoutDictSelectEntity,
)
from custom_components.ecoflow_cloud.sensor import (
    CapacitySensorEntity,
    CyclesSensorEntity,
    InEnergySensorEntity,
    InEnergySolarSensorEntity,
    InMilliampSensorEntity,
    InVoltSensorEntity,
    InWattsSensorEntity,
    LevelSensorEntity,
    MilliVoltSensorEntity,
    OutEnergySensorEntity,
    OutWattsSensorEntity,
    QuotaStatusSensorEntity,
    RemainSensorEntity,
    StateOfHealthSensorEntity,
    TempSensorEntity,
)
from custom_components.ecoflow_cloud.switch import BeeperEntity, EnabledEntity

_LOGGER = logging.getLogger(__name__)


class PackType:
    """Detected type of battery pack"""
    MAIN = "main"
    EXPANSION = "expansion"
    RAPID_POWER_BANK = "rapid_power_bank"


def _identify_pack_type(bms_data: dict[str, Any]) -> str:
    """Identify pack type from BMS heartbeat data.

    Heuristics:
    - Rapid Power Bank: pack_sn contains "PC0C" or "PB" in SN
    - Expansion Battery: pack num > 0
    - Main Battery: pack num == 0
    """
    pack_sn = str(bms_data.get("bms_sn", "") or bms_data.get("pack_sn", ""))

    # Rapid Power Bank typically has "PC0C" or "PB" in SN
    if "PC0C" in pack_sn or "PB" in pack_sn:
        return PackType.RAPID_POWER_BANK

    # Otherwise assume expansion battery if pack num > 0
    if bms_data.get("num", 0) > 0:
        return PackType.EXPANSION

    return PackType.MAIN


def _get_pack_display_name(pack_type: str) -> str:
    """Get display name for pack type"""
    if pack_type == PackType.RAPID_POWER_BANK:
        return "Rapid Power Bank"
    elif pack_type == PackType.EXPANSION:
        return "Expansion Battery"
    return "Main Battery"


def _apply_main_pack_legacy_keys(data: dict[str, Any]) -> None:
    """Keep the pre-pack entity keys fed by the main pack's dedicated telemetry."""
    if "bms_pack0_soc" in data:
        data["bms_batt_soc"] = data["bms_pack0_soc"]
    if "bms_pack0_soh" in data:
        data["cms_batt_soh"] = data["bms_pack0_soh"]


def _create_pack_sensors(
    client: EcoflowApiClient,
    device: River3,
    pack_num: int,
    pack_type_hint: str | None = None,
) -> list[SensorEntity]:
    """Create sensor entities for a battery pack with appropriate names.

    Args:
        client: EcoFlow API client
        device: River3 device instance
        pack_num: Pack number (0, 1, 2, etc.)
        pack_type_hint: Override detected pack type (for testing)

    Returns:
        List of sensor entities for this pack
    """
    if pack_num == 0:
        # Main battery - always present
        return [
            LevelSensorEntity(client, device, "bms_pack0_soc", const.MAIN_BATTERY_LEVEL)
            .attr("bms_pack0_design_cap", const.ATTR_DESIGN_CAPACITY, 0)
            .attr("bms_pack0_full_cap", const.ATTR_FULL_CAPACITY, 0)
            .attr("bms_pack0_remain_cap", const.ATTR_REMAIN_CAPACITY, 0),
            CapacitySensorEntity(client, device, "bms_pack0_design_cap", const.MAIN_DESIGN_CAPACITY, False),
            CapacitySensorEntity(client, device, "bms_pack0_full_cap", const.MAIN_FULL_CAPACITY, False),
            CapacitySensorEntity(client, device, "bms_pack0_remain_cap", const.MAIN_REMAIN_CAPACITY, False),
            StateOfHealthSensorEntity(client, device, "bms_pack0_soh", const.SOH),
            CyclesSensorEntity(client, device, "bms_pack0_cycles", const.CYCLES),
            TempSensorEntity(client, device, "bms_pack0_temp", const.BATTERY_TEMP, False, True)
            .attr("bms_pack0_min_cell_temp", const.ATTR_MIN_CELL_TEMP, 0)
            .attr("bms_pack0_max_cell_temp", const.ATTR_MAX_CELL_TEMP, 0),
            TempSensorEntity(client, device, "bms_pack0_min_cell_temp", const.MIN_CELL_TEMP, False),
            TempSensorEntity(client, device, "bms_pack0_max_cell_temp", const.MAX_CELL_TEMP, False),
            MilliVoltSensorEntity(client, device, "bms_pack0_vol", const.BATTERY_VOLT, False)
            .attr("bms_pack0_min_cell_vol", const.ATTR_MIN_CELL_VOLT, 0)
            .attr("bms_pack0_max_cell_vol", const.ATTR_MAX_CELL_VOLT, 0),
            MilliVoltSensorEntity(client, device, "bms_pack0_min_cell_vol", const.MIN_CELL_VOLT, False),
            MilliVoltSensorEntity(client, device, "bms_pack0_max_cell_vol", const.MAX_CELL_VOLT, False),
        ]

    # For packs 1+, generate names based on device type
    # Start with generic/slave defaults, will be overridden based on actual device type
    if pack_num == 1:
        level_const = "Secondary Battery Level"  # Generic name, will be overridden at runtime
        soh_const = "Secondary Battery State of Health"
        cycles_const = "Secondary Battery Cycles"
        temp_const = "Secondary Battery Temperature"
        volt_const = "Secondary Battery Voltage"
        des_cap_const = "Secondary Battery Design Capacity"
        full_cap_const = "Secondary Battery Full Capacity"
        remain_cap_const = "Secondary Battery Remain Capacity"
        min_cell_temp_const = "Secondary Battery Min Cell Temperature"
        max_cell_temp_const = "Secondary Battery Max Cell Temperature"
        min_cell_volt_const = "Secondary Battery Min Cell Voltage"
        max_cell_volt_const = "Secondary Battery Max Cell Voltage"
    else:
        level_const = f"Battery Pack {pack_num} Level"
        soh_const = f"Battery Pack {pack_num} State of Health"
        cycles_const = f"Battery Pack {pack_num} Cycles"
        temp_const = f"Battery Pack {pack_num} Temperature"
        volt_const = f"Battery Pack {pack_num} Voltage"
        des_cap_const = f"Battery Pack {pack_num} Design Capacity"
        full_cap_const = f"Battery Pack {pack_num} Full Capacity"
        remain_cap_const = f"Battery Pack {pack_num} Remain Capacity"
        min_cell_temp_const = f"Battery Pack {pack_num} Min Cell Temperature"
        max_cell_temp_const = f"Battery Pack {pack_num} Max Cell Temperature"
        min_cell_volt_const = f"Battery Pack {pack_num} Min Cell Voltage"
        max_cell_volt_const = f"Battery Pack {pack_num} Max Cell Voltage"

    return [
        LevelSensorEntity(
            client, device, f"bms_pack{pack_num}_soc",
            level_const, False, True
        )
        .attr(f"bms_pack{pack_num}_design_cap", const.ATTR_DESIGN_CAPACITY, 0)
        .attr(f"bms_pack{pack_num}_full_cap", const.ATTR_FULL_CAPACITY, 0)
        .attr(f"bms_pack{pack_num}_remain_cap", const.ATTR_REMAIN_CAPACITY, 0),
        CapacitySensorEntity(
            client, device, f"bms_pack{pack_num}_design_cap",
            des_cap_const, False
        ),
        CapacitySensorEntity(
            client, device, f"bms_pack{pack_num}_full_cap",
            full_cap_const, False
        ),
        CapacitySensorEntity(
            client, device, f"bms_pack{pack_num}_remain_cap",
            remain_cap_const, False
        ),
        StateOfHealthSensorEntity(client, device, f"bms_pack{pack_num}_soh", soh_const),
        CyclesSensorEntity(client, device, f"bms_pack{pack_num}_cycles", cycles_const, False, True),
        TempSensorEntity(client, device, f"bms_pack{pack_num}_temp", temp_const, False, True)
        .attr(f"bms_pack{pack_num}_min_cell_temp", const.ATTR_MIN_CELL_TEMP, 0)
        .attr(f"bms_pack{pack_num}_max_cell_temp", const.ATTR_MAX_CELL_TEMP, 0),
        TempSensorEntity(
            client, device, f"bms_pack{pack_num}_min_cell_temp",
            min_cell_temp_const, False
        ),
        TempSensorEntity(
            client, device, f"bms_pack{pack_num}_max_cell_temp",
            max_cell_temp_const, False
        ),
        MilliVoltSensorEntity(client, device, f"bms_pack{pack_num}_vol", volt_const, False)
        .attr(f"bms_pack{pack_num}_min_cell_vol", const.ATTR_MIN_CELL_VOLT, 0)
        .attr(f"bms_pack{pack_num}_max_cell_vol", const.ATTR_MAX_CELL_VOLT, 0),
        MilliVoltSensorEntity(
            client, device, f"bms_pack{pack_num}_min_cell_vol",
            min_cell_volt_const, False
        ),
        MilliVoltSensorEntity(
            client, device, f"bms_pack{pack_num}_max_cell_vol",
            max_cell_volt_const, False
        ),
    ]


class River3CommandMessage(PrivateAPIMessageProtocol):
    """Message wrapper for River 3 protobuf commands."""

    def __init__(
        self,
        payload: ef_river3_pb2.River3SetCommand,
        packet: ef_river3_pb2.River3SendHeaderMsg,
    ):
        self._packet = packet
        self._payload = payload

    @override
    def to_mqtt_payload(self):
        return self._packet.SerializeToString()

    @override
    def to_dict(self) -> dict:
        payload_dict = MessageToDict(self._payload, preserving_proto_field_name=True)

        result = MessageToDict(self._packet, preserving_proto_field_name=True)
        result["msg"][0]["pdata"] = {type(self._payload).__name__: payload_dict}
        result["msg"][0].pop("seq", None)
        return {type(self._packet).__name__: result}


def _create_river3_proto_command(field_name: str, value: int, device_sn: str, data_len: int | None = None):
    """Create a protobuf command for River 3."""
    # Build the command using the generated protobuf class
    payload = ef_river3_pb2.River3SetCommand()
    try:
        setattr(payload, field_name, int(value))
    except AttributeError:
        _LOGGER.error("Unknown River3 set field: %s", field_name)
        return None

    pdata = payload.SerializeToString()

    packet = ef_river3_pb2.River3SendHeaderMsg()
    message = packet.msg.add()

    message.src = 32
    message.dest = 2
    message.d_src = 1
    message.d_dest = 1
    message.cmd_func = 254
    message.cmd_id = 17
    message.need_ack = 1
    message.seq = Message.gen_seq()
    message.product_id = 1
    message.version = 19
    message.payload_ver = 1
    message.device_sn = device_sn
    message.data_len = data_len if data_len is not None else len(pdata)
    message.pdata = pdata

    return River3CommandMessage(payload, packet)


def _create_river3_energy_backup_command(energy_backup_en: int | None, energy_backup_start_soc: int, device_sn: str):
    """Create a protobuf command for River 3 energy backup settings."""
    # Build the command using the generated protobuf classes
    payload = ef_river3_pb2.River3SetCommand()
    payload.cfg_energy_backup.energy_backup_start_soc = int(energy_backup_start_soc)
    if energy_backup_en is not None:
        payload.cfg_energy_backup.energy_backup_en = int(energy_backup_en)

    pdata = payload.SerializeToString()

    packet = ef_river3_pb2.River3SendHeaderMsg()
    message = packet.msg.add()

    message.src = 32
    message.dest = 2
    message.d_src = 1
    message.d_dest = 1
    message.cmd_func = 254
    message.cmd_id = 17
    message.need_ack = 1
    message.seq = int(time.time() * 1000) % 2147483647
    message.product_id = 1
    message.version = 19
    message.payload_ver = 1
    message.device_sn = device_sn
    message.data_len = len(pdata)
    message.pdata = pdata

    return River3CommandMessage(payload, packet)


BMS_HEARTBEAT_COMMANDS: set[tuple[int, int]] = {
    (3, 1),
    (3, 2),
    (3, 30),
    (3, 50),
    (32, 1),
    (32, 3),
    (32, 50),
    (32, 51),
    (32, 52),
    (254, 24),
    (254, 25),
    (254, 26),
    (254, 27),
    (254, 28),
    (254, 29),
    (254, 30),
}


class River3ChargingStateSensorEntity(BaseSensorEntity):
    """Sensor for battery charging state."""

    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_icon = "mdi:battery-charging"

    def _update_value(self, val: Any) -> bool:
        if val == 0:
            return super()._update_value("idle")
        elif val == 1:
            return super()._update_value("discharging")
        elif val == 2:
            return super()._update_value("charging")
        else:
            return False


class OutWattsAbsSensorEntity(OutWattsSensorEntity):
    """Output power sensor that uses absolute value."""

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(abs(int(val)))


class River3(BaseInternalDevice):
    """EcoFlow River 3 device implementation using protobuf decoding."""

    _reports_bms_soh: bool = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._detected_pack_types: dict[int, str] = {}
        self._pack1_entities: list[SensorEntity] = []

    def _update_pack1_entity_names(self, pack_type: str) -> None:
        """Update pack1 entity display names based on detected device type."""
        if not self._pack1_entities:
            return

        # Map device type to name prefixes
        prefixes = {
            PackType.EXPANSION: "Expansion Battery",
            PackType.RAPID_POWER_BANK: "Rapid Power Bank",
        }
        prefix = prefixes.get(pack_type, "Secondary Battery")

        # Name mappings from generic names to device-specific names
        name_updates = {
            "Secondary Battery Level": f"{prefix} Level",
            "Secondary Battery State of Health": f"{prefix} State of Health",
            "Secondary Battery Cycles": f"{prefix} Cycles",
            "Secondary Battery Temperature": f"{prefix} Temperature",
            "Secondary Battery Voltage": f"{prefix} Voltage",
            "Secondary Battery Design Capacity": f"{prefix} Design Capacity",
            "Secondary Battery Full Capacity": f"{prefix} Full Capacity",
            "Secondary Battery Remain Capacity": f"{prefix} Remain Capacity",
            "Secondary Battery Min Cell Temperature": f"{prefix} Min Cell Temperature",
            "Secondary Battery Max Cell Temperature": f"{prefix} Max Cell Temperature",
            "Secondary Battery Min Cell Voltage": f"{prefix} Min Cell Voltage",
            "Secondary Battery Max Cell Voltage": f"{prefix} Max Cell Voltage",
        }

        for entity in self._pack1_entities:
            if hasattr(entity, "_attr_name") and entity._attr_name in name_updates:
                entity._attr_name = name_updates[entity._attr_name]
                if getattr(entity, "hass", None) is not None:
                    entity.schedule_update_ha_state()

    @staticmethod
    def default_charging_power_step() -> int:
        return 50

    @override
    def sensors(self, client: EcoflowApiClient) -> list[SensorEntity]:
        self._pack1_entities = _create_pack_sensors(client, self, 1)
        return [
            # bms_design_cap/bms_full_cap/bms_remain_cap (DisplayPropertyUpload /
            # RuntimePropertyUpload) never populate on real hardware; the equivalent
            # BMSHeartBeatReport fields for the main pack (num=0), exposed under
            # bms_pack0_*, do.
            LevelSensorEntity(client, self, "bms_batt_soc", const.MAIN_BATTERY_LEVEL)
            .attr("bms_pack0_design_cap", const.ATTR_DESIGN_CAPACITY, 0)
            .attr("bms_pack0_full_cap", const.ATTR_FULL_CAPACITY, 0)
            .attr("bms_pack0_remain_cap", const.ATTR_REMAIN_CAPACITY, 0),
            CapacitySensorEntity(client, self, "bms_pack0_design_cap", const.MAIN_DESIGN_CAPACITY, False),
            CapacitySensorEntity(client, self, "bms_pack0_full_cap", const.MAIN_FULL_CAPACITY, False),
            CapacitySensorEntity(client, self, "bms_pack0_remain_cap", const.MAIN_REMAIN_CAPACITY, False),
            StateOfHealthSensorEntity(client, self, "cms_batt_soh", const.SOH),
            LevelSensorEntity(client, self, "cms_batt_soc", const.COMBINED_BATTERY_LEVEL),
            River3ChargingStateSensorEntity(client, self, "bms_chg_dsg_state", const.BATTERY_CHARGING_STATE),
            InWattsSensorEntity(client, self, "pow_in_sum_w", const.TOTAL_IN_POWER).with_energy(),
            OutWattsSensorEntity(client, self, "pow_out_sum_w", const.TOTAL_OUT_POWER).with_energy(),
            InWattsSensorEntity(client, self, "pow_get_pv", const.SOLAR_IN_POWER),
            InMilliampSensorEntity(client, self, "plug_in_info_pv_amp", const.SOLAR_IN_CURRENT),
            InWattsSensorEntity(client, self, "pow_get_ac_in", const.AC_IN_POWER),
            OutWattsAbsSensorEntity(client, self, "pow_get_ac_out", const.AC_OUT_POWER),
            InVoltSensorEntity(client, self, "plug_in_info_ac_in_vol", const.AC_IN_VOLT),
            OutWattsSensorEntity(client, self, "pow_get_12v", const.DC_OUT_POWER),
            OutWattsAbsSensorEntity(client, self, "pow_get_typec1", const.TYPEC_1_OUT_POWER),
            OutWattsAbsSensorEntity(client, self, "pow_get_qcusb1", const.USB_QC_1_OUT_POWER),
            OutWattsAbsSensorEntity(client, self, "pow_get_qcusb2", const.USB_QC_2_OUT_POWER),
            RemainSensorEntity(client, self, "bms_chg_rem_time", const.CHARGE_REMAINING_TIME),
            RemainSensorEntity(client, self, "bms_dsg_rem_time", const.DISCHARGE_REMAINING_TIME),
            RemainSensorEntity(client, self, "cms_chg_rem_time", const.REMAINING_TIME),
            TempSensorEntity(client, self, "temp_pcs_dc", "PCS DC Temperature"),
            TempSensorEntity(client, self, "temp_pcs_ac", "PCS AC Temperature"),
            TempSensorEntity(client, self, "bms_min_cell_temp", const.BATTERY_TEMP).attr(
                "bms_max_cell_temp", const.ATTR_MAX_CELL_TEMP, 0
            ),
            TempSensorEntity(client, self, "bms_max_cell_temp", const.MAX_CELL_TEMP, False),
            # bms_batt_vol/bms_min_cell_vol/bms_max_cell_vol never populate either;
            # same fix, same reason - read the main pack's BMSHeartBeatReport data
            # instead. bms_pack0_vol is millivolts (like the slave pack's), hence
            # MilliVoltSensorEntity rather than a Volts-scale sensor.
            MilliVoltSensorEntity(client, self, "bms_pack0_vol", const.BATTERY_VOLT, False)
            .attr("bms_pack0_min_cell_vol", const.ATTR_MIN_CELL_VOLT, 0)
            .attr("bms_pack0_max_cell_vol", const.ATTR_MAX_CELL_VOLT, 0),
            MilliVoltSensorEntity(client, self, "bms_pack0_min_cell_vol", const.MIN_CELL_VOLT, False),
            MilliVoltSensorEntity(client, self, "bms_pack0_max_cell_vol", const.MAX_CELL_VOLT, False),
            CyclesSensorEntity(client, self, "bms_pack0_cycles", const.CYCLES),
            OutEnergySensorEntity(client, self, "ac_out_energy", "AC Output Energy"),
            InEnergySensorEntity(client, self, "ac_in_energy", "AC Input Energy"),
            InEnergySolarSensorEntity(client, self, "pv_in_energy", const.SOLAR_IN_ENERGY),
            OutEnergySensorEntity(client, self, "dc12v_out_energy", "DC 12V Output Energy", False),
            OutEnergySensorEntity(client, self, "typec_out_energy", "Type-C Output Energy", False),
            OutEnergySensorEntity(client, self, "usba_out_energy", "USB-A Output Energy", False),
            # River 3 Plus secondary pack (expansion battery or Rapid Power Bank)
            # Labeled as "Extra Battery" for expansion or shown separately for Rapid Power Bank
            # in the EcoFlow app (BMSHeartBeatReport num=1; num=0 is the built-in main pack).
            # Stays unavailable on units without one; auto-enables itself once real data arrives.
            # Device type detection happens at runtime and is logged when data arrives.
            *self._pack1_entities,
            QuotaStatusSensorEntity(client, self),
        ]

    @override
    def numbers(self, client: EcoflowApiClient) -> list[NumberEntity]:
        device = self
        return [
            MaxBatteryLevelEntity(
                client,
                self,
                "cms_max_chg_soc",
                const.MAX_CHARGE_LEVEL,
                50,
                100,
                lambda value: _create_river3_proto_command("cms_max_chg_soc", int(value), device.device_data.sn),
            ),
            MinBatteryLevelEntity(
                client,
                self,
                "cms_min_dsg_soc",
                const.MIN_DISCHARGE_LEVEL,
                0,
                30,
                lambda value: _create_river3_proto_command("cms_min_dsg_soc", int(value), device.device_data.sn),
            ),
            ChargingPowerEntity(
                client,
                self,
                "plug_in_info_ac_in_chg_pow_max",
                const.AC_CHARGING_POWER,
                50,
                305,
                lambda value: _create_river3_proto_command(
                    "plug_in_info_ac_in_chg_pow_max", int(value), device.device_data.sn
                ),
            ),
            BatteryBackupLevel(
                client,
                self,
                "energy_backup_start_soc",
                const.BACKUP_RESERVE_LEVEL,
                5,
                100,
                "cms_min_dsg_soc",
                "cms_max_chg_soc",
                5,
                lambda value: _create_river3_energy_backup_command(1, int(value), device.device_data.sn),
            ),
        ]

    @override
    def switches(self, client: EcoflowApiClient) -> list[SwitchEntity]:
        device = self
        return [
            BeeperEntity(
                client,
                self,
                "en_beep",
                const.BEEPER,
                lambda value: _create_river3_proto_command(
                    "en_beep", 1 if value else 0, device.device_data.sn, data_len=2
                ),
            ),
            EnabledEntity(
                client,
                self,
                "cfg_ac_out_open",
                const.AC_ENABLED,
                lambda value, params=None: _create_river3_proto_command(
                    "cfg_ac_out_open", 1 if value else 0, device.device_data.sn
                ),
            ),
            EnabledEntity(
                client,
                self,
                "xboost_en",
                const.XBOOST_ENABLED,
                lambda value, params=None: _create_river3_proto_command(
                    "xboost_en", 1 if value else 0, device.device_data.sn
                ),
            ),
            EnabledEntity(
                client,
                self,
                "cfg_dc12v_out_open",
                const.DC_ENABLED,
                lambda value, params=None: _create_river3_proto_command(
                    "cfg_dc12v_out_open", 1 if value else 0, device.device_data.sn
                ),
            ),
            EnabledEntity(
                client,
                self,
                "output_power_off_memory",
                const.AC_ALWAYS_ENABLED,
                lambda value, params=None: _create_river3_proto_command(
                    "output_power_off_memory", 1 if value else 0, device.device_data.sn
                ),
            ),
            EnabledEntity(
                client,
                self,
                "energy_backup_en",
                const.BP_ENABLED,
                lambda value, params=None: _create_river3_energy_backup_command(
                    1 if value else None,
                    params.get("energy_backup_start_soc", 5) if params else 5,
                    device.device_data.sn,
                ),
            ),
        ]

    @override
    def selects(self, client: EcoflowApiClient) -> list[SelectEntity]:
        device = self
        dc_charge_current_options = {"4A": 4, "6A": 6, "8A": 8}
        return [
            DictSelectEntity(
                client,
                self,
                "plug_in_info_pv_dc_amp_max",
                const.DC_CHARGE_CURRENT,
                dc_charge_current_options,
                lambda value: _create_river3_proto_command(
                    "plug_in_info_pv_dc_amp_max", int(value), device.device_data.sn
                ),
            ),
            DictSelectEntity(
                client,
                self,
                "pv_chg_type",
                const.DC_MODE,
                const.DC_MODE_OPTIONS,
                lambda value: _create_river3_proto_command("pv_chg_type", int(value), device.device_data.sn),
            ),
            TimeoutDictSelectEntity(
                client,
                self,
                "screen_off_time",
                const.SCREEN_TIMEOUT,
                const.SCREEN_TIMEOUT_OPTIONS,
                lambda value: _create_river3_proto_command("screen_off_time", int(value), device.device_data.sn),
            ),
            TimeoutDictSelectEntity(
                client,
                self,
                "dev_standby_time",
                const.UNIT_TIMEOUT,
                const.UNIT_TIMEOUT_OPTIONS,
                lambda value: _create_river3_proto_command("dev_standby_time", int(value), device.device_data.sn),
            ),
            TimeoutDictSelectEntity(
                client,
                self,
                "ac_standby_time",
                const.AC_TIMEOUT,
                const.AC_TIMEOUT_OPTIONS,
                lambda value: _create_river3_proto_command("ac_standby_time", int(value), device.device_data.sn),
            ),
            DictSelectEntity(
                client,
                self,
                "led_mode",
                const.LIGHT_MODE,
                const.LIGHT_MODE_OPTIONS,
                lambda value: _create_river3_proto_command("cfg_led_mode", int(value), device.device_data.sn),
            )
            # It's a light, not a set-and-forget setting like the other selects
            # here - surface it under Controls rather than Configuration.
            .with_category(None),
        ]

    def _decode_all_headers(self, raw_data: bytes) -> dict[str, Any]:
        """Parse a multi-header protobuf message and merge all decoded payloads."""
        try:
            raw_data = base64.b64decode(raw_data, validate=True)
        except Exception:
            pass

        header_msg = ef_river3_pb2.River3HeaderMessage()
        header_msg.ParseFromString(raw_data)

        if not header_msg.header:
            return {}

        merged: dict[str, Any] = {}
        for header in header_msg.header:
            try:
                header_info = {
                    "src": getattr(header, "src", 0),
                    "encType": getattr(header, "enc_type", 0),
                    "seq": getattr(header, "seq", 0),
                    "cmdFunc": getattr(header, "cmd_func", 0),
                    "cmdId": getattr(header, "cmd_id", 0),
                }
                pdata = getattr(header, "pdata", b"")
                if not pdata:
                    continue
                decoded_pdata = self._perform_xor_decode(pdata, header_info)
                decoded = self._decode_message_by_type(decoded_pdata, header_info)
                if decoded:
                    merged.update(decoded)
                else:
                    _LOGGER.debug(
                        "[River3] skipped header cmdFunc=%s cmdId=%s src=%s: nothing decoded",
                        header_info["cmdFunc"],
                        header_info["cmdId"],
                        header_info["src"],
                    )
            except Exception as e:
                _LOGGER.debug("[River3] header decode failed: %s", e)
                continue
        return merged

    @override
    def _prepare_data(self, raw_data: bytes) -> dict[str, Any]:
        """Prepare River 3 data by decoding protobuf and flattening fields."""
        # Status messages and command replies can be JSON rather than protobuf.
        # Anything else is protobuf: handing it to the JSON parser only logs a
        # WARNING + ERROR pair per message (issues #872, #936) and yields {}.
        # No lstrip(): it strips a 0x0a tag, so a 123-byte protobuf header would look like JSON.
        if raw_data[:1] == b"{":
            return super()._prepare_data(raw_data)

        try:
            merged = self._decode_all_headers(raw_data)
            if not merged:
                # raw_data is always protobuf for River 3, never JSON - the
                # generic BaseDevice JSON fallback is guaranteed to fail on it
                # (it'll decode-as-utf8/json.loads and blow up), so don't try.
                _LOGGER.debug("[River3] No recognized fields decoded from message; dropping it.")
                return {}

            # River 3 firmware doesn't send cfg_ac_out_open directly. The
            # live AC output state is carried by flow_info_ac_out instead
            # (verified on a RIVER 3 Plus via MQTT/diagnostics: 2 == output
            # on, 0 == output off, even with no load attached). Prefer that;
            # fall back to the output_power_off_memory heuristic (the AC
            # "always on" memory flag, which only approximates the real
            # state) when flow_info_ac_out is absent. Both are skipped when
            # the firmware sends cfg_ac_out_open directly, so that
            # authoritative value -- like any SetReply -- always wins.
            if "cfg_ac_out_open" not in merged:
                ac_flow = merged.get("flow_info_ac_out")
                if ac_flow in (0, 2):
                    merged["cfg_ac_out_open"] = 1 if ac_flow == 2 else 0
                elif ac_flow is None and "output_power_off_memory" in merged:
                    merged["cfg_ac_out_open"] = (
                        1 if merged["output_power_off_memory"] else 0
                    )

            _apply_main_pack_legacy_keys(merged)
            # Some RIVER 3 units never send bms_batt_soh and report the
            # battery's state of health only as cms_batt_soh (issue #936).
            # Fill the SOH sensor from it until the device has shown that it
            # sends bms_batt_soh itself, which then always wins.
            if "bms_batt_soh" in merged:
                self._reports_bms_soh = True
            elif not self._reports_bms_soh and "cms_batt_soh" in merged:
                merged["bms_batt_soh"] = merged["cms_batt_soh"]

            flat = self._flatten_dict(merged)
            return {"params": flat, "all_fields": merged}
        except Exception as e:
            _LOGGER.debug(f"[River3] Data processing failed: {e}")
            return {}

    def _perform_xor_decode(self, pdata: bytes, header_info: dict[str, Any]) -> bytes:
        """Perform XOR decoding if required by header info."""
        enc_type = header_info.get("encType", 0)
        src = header_info.get("src", 0)
        seq = header_info.get("seq", 0)
        if enc_type == 1 and src != 32:
            return self._xor_decode_pdata(pdata, seq)
        return pdata

    def _xor_decode_pdata(self, pdata: bytes, seq: int) -> bytes:
        """Apply XOR over payload with sequence value."""
        if not pdata:
            return b""

        decoded_payload = bytearray()
        for byte_val in pdata:
            decoded_payload.append((byte_val ^ seq) & 0xFF)

        return bytes(decoded_payload)

    def _decode_message_by_type(self, pdata: bytes, header_info: dict[str, Any]) -> dict[str, Any]:
        """Decode protobuf message based on cmdFunc/cmdId.
        - cmdFunc=254, cmdId=21: DisplayPropertyUpload
        - cmdFunc=254, cmdId=22: RuntimePropertyUpload
        - cmdFunc=254, cmdId=17: Set command
        - cmdFunc=254, cmdId=18: Set reply
        """
        cmd_func = header_info.get("cmdFunc", 0)
        cmd_id = header_info.get("cmdId", 0)
        try:
            if cmd_func == 254 and cmd_id == 21:
                msg_display_upload = ef_river3_pb2.River3DisplayPropertyUpload()
                msg_display_upload.ParseFromString(pdata)
                result = self._protobuf_to_dict(msg_display_upload)
                return self._extract_statistics(result)

            elif cmd_func == 254 and cmd_id == 22:
                msg_runtime_upload = ef_river3_pb2.River3RuntimePropertyUpload()
                msg_runtime_upload.ParseFromString(pdata)
                return self._protobuf_to_dict(msg_runtime_upload)

            elif cmd_func == 254 and cmd_id == 17:
                try:
                    msg_set_command = ef_river3_pb2.River3SetCommand()
                    msg_set_command.ParseFromString(pdata)
                    return self._protobuf_to_dict(msg_set_command)
                except Exception as e:
                    _LOGGER.debug("Failed to decode as River3SetCommand: %s", e)
                    return {}

            elif cmd_func == 254 and cmd_id == 18:
                try:
                    msg_set_reply = ef_river3_pb2.River3SetReply()
                    msg_set_reply.ParseFromString(pdata)
                    result = self._protobuf_to_dict(msg_set_reply)
                    return result if result.get("config_ok", False) else {}
                except Exception as e:
                    _LOGGER.debug(f"Failed to decode as setReply_dp3: {e}")
                    return {}

            elif cmd_func == 32 and cmd_id == 2:
                try:
                    msg_cms_heartbeat = ef_river3_pb2.River3CMSHeartBeatReport()
                    msg_cms_heartbeat.ParseFromString(pdata)
                    return self._protobuf_to_dict(msg_cms_heartbeat)
                except Exception as e:
                    _LOGGER.debug(f"Failed to decode as cmdFunc32_cmdId2_Report: {e}")
                    return {}

            elif self._is_bms_heartbeat(cmd_func, cmd_id):
                try:
                    msg_bms_heartbeat = ef_river3_pb2.River3BMSHeartBeatReport()
                    msg_bms_heartbeat.ParseFromString(pdata)
                    result = self._protobuf_to_dict(msg_bms_heartbeat)
                    # River 3 Plus can report a second (expansion) battery pack over
                    # this same message type, distinguished only by "num". The
                    # unprefixed keys are left as-is (always the most recently seen
                    # pack, same as before) and every pack is additionally exposed
                    # under its own "bms_pack{num}_" namespace so a second pack's
                    # readings don't silently overwrite the first's.
                    pack_num = result.get("num")
                    if pack_num is not None:
                        # Detect pack type (Main, Expansion, or Rapid Power Bank)
                        pack_type = _identify_pack_type(result)
                        prev_type = self._detected_pack_types.get(pack_num)
                        if prev_type != pack_type:
                            self._detected_pack_types[pack_num] = pack_type
                            _LOGGER.debug(
                                f"[River3] Detected pack {pack_num} as {_get_pack_display_name(pack_type)} "
                                f"(sn={result.get('bms_sn')})"
                            )
                            # Update entity names for pack 1 based on detected type
                            if pack_num == 1:
                                self._update_pack1_entity_names(pack_type)
                        result.update({f"bms_pack{pack_num}_{k}": v for k, v in result.items()})
                    return result
                except Exception as e:
                    _LOGGER.debug(f"Failed to decode as BMSHeartBeatReport (cmdFunc={cmd_func}, cmdId={cmd_id}): {e}")
                    return {}

            # Unknown message type - try BMSHeartBeatReport as fallback
            try:
                msg_bms_heartbeat = ef_river3_pb2.River3BMSHeartBeatReport()
                msg_bms_heartbeat.ParseFromString(pdata)
                result = self._protobuf_to_dict(msg_bms_heartbeat)
                if "cycles" in result or "accu_chg_energy" in result or "accu_dsg_energy" in result:
                    return result
            except Exception as e:
                _LOGGER.debug("Failed to decode as fallback BMSHeartBeatReport: %s", e)

            _LOGGER.debug(
                "[River3] Unhandled message type: cmd_func=%s, cmd_id=%s, pdata_len=%d",
                cmd_func,
                cmd_id,
                len(pdata),
            )
            return {}
        except Exception as e:
            _LOGGER.debug(f"Message decode error for cmdFunc={cmd_func}, cmdId={cmd_id}: {e}")
            return {}

    def _is_bms_heartbeat(self, cmd_func: int, cmd_id: int) -> bool:
        """Return True if the pair maps to a BMSHeartBeatReport message."""
        return (cmd_func, cmd_id) in BMS_HEARTBEAT_COMMANDS

    def _flatten_dict(self, d: dict, parent_key: str = "", sep: str = "_") -> dict:
        """Flatten nested dict with underscore separator."""
        items: list[tuple[str, Any]] = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(self._flatten_dict(v, new_key, sep=sep).items())
            else:
                items.append((new_key, v))
        return dict(items)

    def _protobuf_to_dict(self, protobuf_obj: Any) -> dict[str, Any]:
        """Convert protobuf message to dictionary."""
        try:
            from google.protobuf.json_format import MessageToDict

            return MessageToDict(protobuf_obj, preserving_proto_field_name=True)
        except ImportError:
            return self._manual_protobuf_to_dict(protobuf_obj)

    def _extract_statistics(self, data: dict[str, Any]) -> dict[str, Any]:
        """Extract statistics from display_statistics_sum into flat fields."""
        stats_sum = data.get("display_statistics_sum", {})
        list_info = stats_sum.get("list_info", [])

        if not list_info:
            return data

        for item in list_info:
            stat_obj = item.get("statistics_object") or item.get("statisticsObject")
            stat_content = item.get("statistics_content") or item.get("statisticsContent")

            if stat_obj is not None and stat_content is not None:
                if isinstance(stat_obj, str) and stat_obj.startswith("STATISTICS_OBJECT_"):
                    field_name = stat_obj.replace("STATISTICS_OBJECT_", "").lower()
                    data[field_name] = stat_content
                elif isinstance(stat_obj, int):
                    try:
                        enum_name = ef_river3_pb2.River3StatisticsObject.Name(stat_obj)
                        if enum_name.startswith("STATISTICS_OBJECT_"):
                            field_name = enum_name.replace("STATISTICS_OBJECT_", "").lower()
                            data[field_name] = stat_content
                    except ValueError as e:
                        _LOGGER.debug(
                            "Failed to get enum name for statistics object %s: %s",
                            stat_obj,
                            e,
                        )

        return data

    def _manual_protobuf_to_dict(self, protobuf_obj: Any) -> dict[str, Any]:
        """Convert protobuf object to dict manually (fallback)."""
        result: dict[str, Any] = {}
        for field, value in protobuf_obj.ListFields():
            if field.label == field.LABEL_REPEATED:
                result[field.name] = list(value)
            elif hasattr(value, "ListFields"):  # nested message
                result[field.name] = self._manual_protobuf_to_dict(value)
            else:
                result[field.name] = value
        return result

    @override
    def _prepare_data_set_reply_topic(self, raw_data: bytes) -> PreparedData:
        """Parse set/get reply data - try protobuf, fall back to quiet JSON."""
        try:
            try:
                raw_data = base64.b64decode(raw_data, validate=True)
            except Exception:
                pass

            header_msg = ef_river3_pb2.River3HeaderMessage()
            header_msg.ParseFromString(raw_data)

            if header_msg.header:
                header = header_msg.header[0]
                pdata = getattr(header, "pdata", b"")
                if pdata:
                    try:
                        enc_type = getattr(header, "enc_type", 0)
                        src = getattr(header, "src", 0)
                        seq = getattr(header, "seq", 0)
                        if enc_type == 1 and src != 32:
                            pdata = self._xor_decode_pdata(pdata, seq)

                        reply_msg = ef_river3_pb2.River3SetReply()
                        reply_msg.ParseFromString(pdata)
                        result = self._protobuf_to_dict(reply_msg)
                        return PreparedData(None, {"params": self._flatten_dict(result)}, {"proto": raw_data.hex()})
                    except Exception as e:
                        _LOGGER.debug(f"Failed to parse as River3SetReply: {e}")
        except Exception as e:
            _LOGGER.debug(f"Protobuf parse failed for set_reply: {e}")

        return PreparedData(None, None, {"proto": raw_data.hex()})
