"""EcoFlow DELTA 3 1000 Air device implementation.

The DELTA 3 1000 Air speaks the DELTA 3 protobuf protocol: it publishes the
same DisplayPropertyUpload (254/21), RuntimePropertyUpload (254/22), CMS
heartbeat (32/2) and BMS heartbeat (32/50) messages with the same field
numbers, so it reuses the whole Delta3 decode path and command builders.

It has fewer outputs than the DELTA 3: one USB-C, one USB-A and no 12 V car
outlet. Its telemetry carries no ``pow_get_12v``, ``flow_info_12v``,
``cfg_dc12v_out_open``, ``dc_standby_time`` or ``plug_in_info_pv_dc_amp_max``,
so the entities built on those keys would stay "unknown" forever. The second
USB-A port's ``pow_get_qcusb2`` is still sent, always 0, so it is dropped too.

The EcoFlow app offers no energy strategy screen for it (Self-Powered,
Scheduled, TOU), no backup reserve, beeper or USB output setting, so the
Energy Strategy select, the Backup Reserve SOC, the legacy ``energy_backup_*``
pair and the Beeper and USB Enabled switches are dropped as well.

With a single port of each kind, the DELTA 3 "(1)" suffixes are dropped from
the USB-C and USB-A sensor names. ``output_power_off_memory`` is named after
the app's "Output port memory" instead of the DELTA 3 "AC Always On".

Its AC charger is also smaller: the EcoFlow app limits AC charging power to
50-500 W in 1 W steps, against 100-1500 W in 50 W steps on the DELTA 3. The
AC charging mode options are named after the app's "AC charging speed"
screen: Customize, Optimized battery charging and Quiet charging.

The app couples mode and power both ways. Moving its slider selects
Customize, which the inherited AC Charging Power command already does (it
sends ``plug_in_info_ac_in_chg_mode = 0`` with the wattage). Picking Quiet
charging or Optimized battery charging sets the power to 100 W or 300 W; the
device does not do that by itself, so the mode command here sends the matching
wattage in the same SET message. Customize sends the mode alone, so the device
keeps its wattage.

The DELTA 3 Grid Bypass switch has no counterpart in the app and the device
never reports ``ban_bypass_en``, so it is dropped. The app has two settings the
DELTA 3 does not have (both captured from the app):

* High-sensitivity UPS mode narrows the grid voltage window outside which the
  device switches to battery: 190-260 V when on, 175-265 V when off. It is set
  with fields 603/604 and reported in fields 1678/1679.
* Car input limits the car charging current to 4-8 A. It is set with field
  126, a ``{1: 1, 2: 1, 3: amps}`` message, and reported in field 125, a
  list of such entries (field 1), as the one with the same ``1: 1, 2: 1`` key.

The Air always reports ``bms_chg_dsg_state`` as 0, so the DELTA 3 Battery
Charging State sensor would stay "idle" forever. ``cms_chg_dsg_state`` in the
same message follows the battery, with the same 0/1/2 values, so the sensor
reads that instead.

Battery Power reads ``pow_get_bms``, the power at the battery itself. It is
positive while charging and negative while discharging. While charging it is
lower than AC In Power (41 W against 98 W seen).

Screen brightness (0-100 %) is set with the declared ``lcd_light`` field and
reported in DisplayPropertyUpload field 5.
"""

from typing import Any, override

from homeassistant.components.number import NumberEntity
from homeassistant.components.select import SelectEntity
from homeassistant.components.sensor import SensorEntity
from homeassistant.components.switch import SwitchEntity

from custom_components.ecoflow_cloud.api import EcoflowApiClient
from custom_components.ecoflow_cloud.devices import const
from custom_components.ecoflow_cloud.devices.internal.delta3 import (
    Delta3,
    Delta3ChargingStateSensorEntity,
    Delta3CommandMessage,
    _create_delta3_proto_command,
    _wrap_delta3_set_command,
)
from custom_components.ecoflow_cloud.devices.internal.proto import ef_delta3_pb2 as delta3_pb2
from custom_components.ecoflow_cloud.number import BrightnessLevelEntity
from custom_components.ecoflow_cloud.select import DictSelectEntity
from custom_components.ecoflow_cloud.sensor import WattsSensorEntity
from custom_components.ecoflow_cloud.switch import EnabledEntity

# Keys of DELTA 3 entities for hardware or features the Air does not have.
_UNSUPPORTED_KEYS = frozenset(
    {
        "pow_get_12v",  # DC Out Power
        "cfg_dc12v_out_open",  # DC (12 V) Enabled
        "dc_standby_time",  # DC Timeout
        "plug_in_info_pv_dc_amp_max",  # DC Charge Current
        "pow_get_qcusb2",  # USB QC (2) Out Power
        "energy_strategy_mode",  # Energy Strategy
        "backup_reverse_soc",  # Backup Reserve SOC
        "energy_backup_en",  # Backup Reserve Enabled
        "energy_backup_start_soc",  # Backup Reserve Level
        "en_beep",  # Beeper
        "cfg_usb_open",  # USB Enabled
        "ban_bypass_en",  # Grid Bypass
    }
)

# The Air has one port of each kind, so the "(1)" suffix is dropped.
_SENSOR_NAMES = {
    "pow_get_typec1": const.TYPEC_OUT_POWER,
    "pow_get_qcusb1": const.USB_OUT_POWER,
}

_SWITCH_NAMES = {
    "output_power_off_memory": "Output Port Memory",
}

# Same values as the DELTA 3 (0 = custom watts, 1 = auto, 2 = silent), named
# and ordered as on the app's "AC charging speed" screen.
AC_CHARGE_MODE_OPTIONS = {
    "Customize": 0,
    "Optimized battery charging": 1,
    "Quiet charging": 2,
}

# AC charging power the app sets along with each mode; None sends the mode alone.
AC_CHARGE_MODE_POWER: dict[int, int | None] = {0: None, 1: 300, 2: 100}

AC_CHARGING_POWER_MIN = 50
AC_CHARGING_POWER_MAX = 500

# Grid voltage window (low, high) for High-sensitivity UPS mode on and off.
UPS_HIGH_SENSITIVITY_VOLTS = (190, 260)
UPS_NORMAL_VOLTS = (175, 265)

CAR_INPUT_CURRENT_OPTIONS = {f"{amps}A": amps for amps in range(4, 9)}

# Keys of the entities only the Air has. Their unique ids are built from them.
UPS_HIGH_SENSITIVITY_KEY = "ups_high_sensitivity"
CAR_INPUT_CURRENT_KEY = "car_in_amp_max"
SCREEN_BRIGHTNESS_KEY = "lcd_light"


def _create_ac_charge_mode_command(mode: int, device_sn: str) -> Delta3CommandMessage:
    """Set the AC charging mode and, as the app does, its charging power."""
    payload = delta3_pb2.Delta3SetCommand(plug_in_info_ac_in_chg_mode=mode)
    power = AC_CHARGE_MODE_POWER.get(mode)
    if power is not None:
        payload.plug_in_info_ac_in_chg_pow_max = power
    return _wrap_delta3_set_command(payload, device_sn)


def _create_ups_high_sensitivity_command(enabled: int, device_sn: str) -> Delta3CommandMessage:
    low, high = UPS_HIGH_SENSITIVITY_VOLTS if enabled else UPS_NORMAL_VOLTS
    payload = delta3_pb2.Delta3SetCommand(cfg_ups_grid_vol_min=low, cfg_ups_grid_vol_max=high)
    return _wrap_delta3_set_command(payload, device_sn)


def _create_car_input_current_command(amps: int, device_sn: str) -> Delta3CommandMessage:
    setting = delta3_pb2.Delta3PvDcChgSetting(pv_plug_index=1, pv_chg_vol_spec=1, pv_chg_amp_max=amps)
    return _wrap_delta3_set_command(delta3_pb2.Delta3SetCommand(cfg_pv_dc_chg_setting=setting), device_sn)


def _derive_air_settings(result: dict[str, Any]) -> None:
    """Add the keys of the Air entities that no single display field holds."""
    low = result.get("ups_grid_vol_min")
    if low is not None:
        result[UPS_HIGH_SENSITIVITY_KEY] = 1 if low >= UPS_HIGH_SENSITIVITY_VOLTS[0] else 0
    for setting in result.get("pv_dc_chg_setting_list", {}).get("list_info", []):
        if setting.get("pv_plug_index") == 1 and setting.get("pv_chg_vol_spec") == 1 and "pv_chg_amp_max" in setting:
            result[CAR_INPUT_CURRENT_KEY] = setting["pv_chg_amp_max"]


class Delta3Air1000(Delta3):
    """EcoFlow DELTA 3 1000 Air (one USB-C, one USB-A, no 12 V car outlet)."""

    @override
    def sensors(self, client: EcoflowApiClient) -> list[SensorEntity]:
        sensors = [s for s in super().sensors(client) if getattr(s, "mqtt_key", None) not in _UNSUPPORTED_KEYS]
        for sensor in sensors:
            name = _SENSOR_NAMES.get(getattr(sensor, "mqtt_key", ""))
            if name is not None:
                sensor._attr_name = name
        sensors = [
            self._charging_state_sensor(client, s) if isinstance(s, Delta3ChargingStateSensorEntity) else s
            for s in sensors
        ]
        sensors.append(WattsSensorEntity(client, self, "pow_get_bms", "Battery Power").with_icon("mdi:home-battery"))
        return sensors

    def _charging_state_sensor(
        self, client: EcoflowApiClient, inherited: Delta3ChargingStateSensorEntity
    ) -> Delta3ChargingStateSensorEntity:
        """Read the state from the CMS field, keeping the unique_id so existing entities carry over."""
        sensor = Delta3ChargingStateSensorEntity(client, self, "cms_chg_dsg_state", const.BATTERY_CHARGING_STATE)
        sensor._attr_unique_id = inherited._attr_unique_id
        return sensor

    @staticmethod
    @override
    def default_charging_power_step() -> int:
        return 1

    @override
    def numbers(self, client: EcoflowApiClient) -> list[NumberEntity]:
        numbers = [n for n in super().numbers(client) if getattr(n, "mqtt_key", None) not in _UNSUPPORTED_KEYS]
        for number in numbers:
            if getattr(number, "mqtt_key", None) == "plug_in_info_ac_in_chg_pow_max":
                number._attr_native_min_value = AC_CHARGING_POWER_MIN
                number._attr_native_max_value = AC_CHARGING_POWER_MAX
        numbers.append(
            BrightnessLevelEntity(
                client,
                self,
                SCREEN_BRIGHTNESS_KEY,
                const.SCREEN_BRIGHTNESS,
                0,
                100,
                lambda value: _create_delta3_proto_command(SCREEN_BRIGHTNESS_KEY, int(value), self.device_data.sn),
            )
        )
        return numbers

    @override
    def switches(self, client: EcoflowApiClient) -> list[SwitchEntity]:
        switches = [s for s in super().switches(client) if getattr(s, "mqtt_key", None) not in _UNSUPPORTED_KEYS]
        for switch in switches:
            name = _SWITCH_NAMES.get(getattr(switch, "mqtt_key", ""))
            if name is not None:
                switch._attr_name = name
        switches.append(
            EnabledEntity(
                client,
                self,
                UPS_HIGH_SENSITIVITY_KEY,
                "High-Sensitivity UPS Mode",
                lambda value, params=None: _create_ups_high_sensitivity_command(int(value), self.device_data.sn),
            )
        )
        return switches

    @override
    def selects(self, client: EcoflowApiClient) -> list[SelectEntity]:
        selects = [s for s in super().selects(client) if getattr(s, "mqtt_key", None) not in _UNSUPPORTED_KEYS]
        for select in selects:
            if isinstance(select, DictSelectEntity) and select.mqtt_key == "plug_in_info_ac_in_chg_mode":
                select._options_dict = AC_CHARGE_MODE_OPTIONS
                select._options = list(AC_CHARGE_MODE_OPTIONS)
                select._command = lambda value: _create_ac_charge_mode_command(int(value), self.device_data.sn)
        selects.append(
            DictSelectEntity(
                client,
                self,
                CAR_INPUT_CURRENT_KEY,
                "Car Input Current",
                CAR_INPUT_CURRENT_OPTIONS,
                lambda value: _create_car_input_current_command(int(value), self.device_data.sn),
            )
        )
        return selects

    @override
    def _decode_message_by_type(self, pdata: bytes, header_info: dict[str, Any]) -> dict[str, Any]:
        result = super()._decode_message_by_type(pdata, header_info)
        if result and header_info.get("cmdFunc") == 254 and header_info.get("cmdId") == 21:
            _derive_air_settings(result)
        return result
