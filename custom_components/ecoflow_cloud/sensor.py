import inspect
import logging
import re
import struct
import time
from collections import OrderedDict
from collections.abc import Mapping
from datetime import datetime, timedelta
from decimal import Decimal
from typing import Any, override

from homeassistant.components.integration.sensor import (  # pyright: ignore[reportMissingImports]
    IntegrationSensor,
    IntegrationSensorExtraStoredData,
)
from homeassistant.components.sensor import (  # pyright: ignore[reportMissingImports]
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry  # pyright: ignore[reportMissingImports]
from homeassistant.const import (  # pyright: ignore[reportMissingImports]
    PERCENTAGE,
    SIGNAL_STRENGTH_DECIBELS_MILLIWATT,
    STATE_UNAVAILABLE,
    STATE_UNKNOWN,
    UnitOfElectricCurrent,
    UnitOfElectricPotential,
    UnitOfEnergy,
    UnitOfFrequency,
    UnitOfPower,
    UnitOfTemperature,
    UnitOfTime,
)
from homeassistant.core import (  # pyright: ignore[reportMissingImports]
    Event,
    EventStateChangedData,
    HomeAssistant,
    callback,
)
from homeassistant.helpers.entity import EntityCategory  # pyright: ignore[reportMissingImports]
from homeassistant.helpers.entity_platform import AddEntitiesCallback  # pyright: ignore[reportMissingImports]
from homeassistant.helpers.event import async_track_state_change_event  # pyright: ignore[reportMissingImports]
from homeassistant.util import dt  # pyright: ignore[reportMissingImports]

from . import (
    ATTR_DATA_UPDATES,
    ATTR_MQTT_CONNECTED,
    ATTR_QUOTA_REQUESTS,
    ATTR_STATUS_DATA_LAST_UPDATE,
    ATTR_STATUS_LAST_UPDATE,
    ATTR_STATUS_RECONNECTS,
    ATTR_STATUS_SN,
    ATTR_STATUS_UPDATES,
    ECOFLOW_DOMAIN,
)
from .api import EcoflowApiClient
from .devices import BaseDevice, const
from .entities import (
    BaseSensorEntity,
    EcoFlowAbstractDataEntity,
)

_LOGGER = logging.getLogger(__name__)

# HA 2025.8 added a `hass` argument to IntegrationSensor.__init__ and 2026.8 removed it again
_INTEGRATION_SENSOR_TAKES_HASS = "hass" in inspect.signature(IntegrationSensor.__init__).parameters
# HA 2026.11 made `device_class` a required argument of IntegrationSensor.__init__
_INTEGRATION_SENSOR_TAKES_DEVICE_CLASS = "device_class" in inspect.signature(IntegrationSensor.__init__).parameters


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback):
    client: EcoflowApiClient = hass.data[ECOFLOW_DOMAIN][entry.entry_id]
    for device in client.devices.values():
        sensors = device.sensors(client)
        # Add regular sensors
        async_add_entities(sensors)

        # Add integral energy sensors for power sensors that have it enabled
        integral_sensors = filter(lambda s: isinstance(s, WattsSensorEntity) and s.energy_enabled(), sensors)
        async_add_entities([s.energy_sensor() for s in integral_sensors])

        # Add power difference sensors for new HA Energy panel "now" tab
        total_in_power = next(
            filter(
                lambda s: isinstance(s, InWattsSensorEntity) and s.title() == const.TOTAL_IN_POWER,
                sensors,
            ),
            None,
        )
        total_out_power = next(
            filter(
                lambda s: isinstance(s, OutWattsSensorEntity) and s.title() == const.TOTAL_OUT_POWER,
                sensors,
            ),
            None,
        )
        if total_in_power and total_out_power:
            async_add_entities(
                [
                    WattsDifferenceSensorEntity(
                        client,
                        device,
                        const.POWER_DIFFERENCE,
                        total_in_power,
                        total_out_power,
                    )
                ]
            )


class ChargingStateSensorEntity(BaseSensorEntity):
    _attr_default_value: Any = 0
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_icon = "mdi:battery-charging"

    def _update_value(self, val: Any) -> bool:
        if val == 0:
            return super()._update_value("unused")
        elif val == 1:
            return super()._update_value("charging")
        elif val == 2:
            return super()._update_value("discharging")
        else:
            return False


class CyclesSensorEntity(BaseSensorEntity):
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_icon = "mdi:battery-heart-variant"
    _attr_state_class = SensorStateClass.TOTAL_INCREASING


class FanSensorEntity(BaseSensorEntity):
    _attr_default_value: Any = 0
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_icon = "mdi:fan"


class MiscSensorEntity(BaseSensorEntity):
    _attr_entity_category = EntityCategory.DIAGNOSTIC


class RssiSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.SIGNAL_STRENGTH
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_native_unit_of_measurement = SIGNAL_STRENGTH_DECIBELS_MILLIWATT
    _attr_state_class = SensorStateClass.MEASUREMENT


class DcModeStateSensorEntity(MiscSensorEntity):
    """Expose the live DC input mode without duplicating the config select."""

    _attr_icon = "mdi:tune-variant"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._raw_code: int | None = None

    def _runtime_mode(self) -> tuple[int | None, str | None]:
        params = self._device.data.params
        runtime_code = params.get("mppt.chgType")
        if runtime_code is None:
            return None, None
        runtime_code = int(runtime_code)
        if runtime_code == 255:
            return runtime_code, "No active DC input"
        return runtime_code, const.DC_MODE_LABELS.get(runtime_code, f"Unknown ({runtime_code})")

    @property
    def icon(self) -> str | None:
        if self._raw_code == 255:
            return "mdi:power-plug-off-outline"
        if self._raw_code == const.DC_MODE_OPTIONS["Solar Recharging"]:
            return "mdi:solar-power"
        if self._raw_code == const.DC_MODE_OPTIONS["Car Recharging"]:
            return "mdi:car-electric"
        if self._raw_code == const.DC_MODE_OPTIONS["Auto"]:
            return "mdi:tune-variant"
        return "mdi:help-circle-outline"

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        attrs = dict(super().extra_state_attributes or {})
        attrs["raw_code"] = self._raw_code
        configured_code = self._device.data.params.get("mppt.cfgChgType")
        if configured_code is not None:
            configured_code = int(configured_code)
        attrs["configured_code"] = configured_code
        attrs["configured_mode"] = (
            const.DC_MODE_LABELS.get(configured_code, f"Unknown ({configured_code})")
            if configured_code is not None
            else None
        )
        runtime_code, runtime_mode = self._runtime_mode()
        attrs["runtime_code"] = runtime_code
        attrs["runtime_mode"] = runtime_mode
        return attrs

    def _update_value(self, val: Any) -> bool:
        runtime_code = int(val)
        runtime_mode = self._runtime_mode()[1]
        self._raw_code = runtime_code
        label = runtime_mode or f"Unknown ({runtime_code})"
        return super()._update_value(label)

    def _updated(self, data: dict[str, Any]):
        params = self._device.data.params
        runtime_code = params.get("mppt.chgType")
        if runtime_code is None:
            return

        self._attr_available = True
        if self._update_value(runtime_code):
            self.schedule_update_ha_state()


class Ft307FaultCodeSensorEntity(MiscSensorEntity):
    """Decode the FT307 MPPT/DC fault bitmask into readable diagnostics."""

    _attr_icon = "mdi:check-circle-outline"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._raw_code: int | None = None
        self._active_faults: list[dict[str, Any]] = []
        self._unknown_bits: int = 0
        self._suppressed_faults: list[dict[str, Any]] = []

    def _dc_input_is_effectively_idle(self) -> bool:
        params = self._device.data.params
        in_watts = int(params.get("mppt.inWatts", 0) or 0)
        in_vol = int(params.get("mppt.inVol", 0) or 0)
        in_amp = int(params.get("mppt.inAmp", 0) or 0)
        return in_watts == 0 and in_vol < 5000 and in_amp < 100

    @property
    def icon(self) -> str | None:
        if self._active_faults:
            return "mdi:alert-octagon-outline"
        if self._suppressed_faults:
            return "mdi:minus-circle-outline"
        return self._attr_icon

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        attrs = dict(super().extra_state_attributes or {})
        attrs["raw_code"] = self._raw_code
        attrs["active_faults"] = self._active_faults
        if self._suppressed_faults:
            attrs["suppressed_faults"] = self._suppressed_faults
        if self._unknown_bits:
            attrs["unknown_bits"] = self._unknown_bits
        return attrs

    def _update_value(self, val: Any) -> bool:
        code = int(val)
        self._raw_code = code
        self._active_faults = []
        self._unknown_bits = 0
        self._suppressed_faults = []

        if code == 0:
            return super()._update_value("No fault")

        known_mask = 0
        for bit, meta in sorted(const.FT307_FAULTS.items()):
            known_mask |= bit
            if not (code & bit):
                continue
            fault = {"bit": bit, "title": meta["title"], "hint": meta["hint"]}
            if bit == 4096 and self._dc_input_is_effectively_idle():
                self._suppressed_faults.append(fault)
                continue
            self._active_faults.append(fault)

        self._unknown_bits = code & ~known_mask
        if self._unknown_bits:
            self._active_faults.append(
                {
                    "bit": self._unknown_bits,
                    "title": f"Unknown fault bits (0x{self._unknown_bits:X})",
                    "hint": None,
                }
            )

        if not self._active_faults and self._suppressed_faults:
            return super()._update_value("No active DC fault")
        if len(self._active_faults) == 1:
            label = self._active_faults[0]["title"]
        else:
            label = "; ".join(fault["title"] for fault in self._active_faults)

        return super()._update_value(label)


class LevelSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.BATTERY
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_suggested_display_precision = 2


class BatteryLimitSensorEntity(BaseSensorEntity):
    # Charge/discharge SoC limits are configuration thresholds, not the amount of
    # charge left, so they must not use the BATTERY device class (HA defines that
    # as "percentage of battery that is left").
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT


class StateOfHealthSensorEntity(BaseSensorEntity):
    # State of health is a battery wear/health percentage, not the amount of
    # charge left, so it must not use the BATTERY device class (HA defines that
    # as "percentage of battery that is left").
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT


class RemainSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.DURATION
    _attr_native_unit_of_measurement = UnitOfTime.MINUTES
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0
    _max_minutes = 5000  # anything above reads 0

    def _update_value(self, val: Any) -> Any:
        ival = int(val)
        if ival < 0 or ival > self._max_minutes:
            ival = 0

        return super()._update_value(ival)


class SecondsRemainSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.DURATION
    _attr_native_unit_of_measurement = UnitOfTime.SECONDS
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0

    def _update_value(self, val: Any) -> Any:
        ival = int(val)
        if ival < 0 or ival > 5000:
            ival = 0

        return super()._update_value(ival)


class TempSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.TEMPERATURE
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_native_unit_of_measurement = UnitOfTemperature.CELSIUS
    _attr_state_class = SensorStateClass.MEASUREMENT


class CelsiusSensorEntity(TempSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val))


class DecicelsiusSensorEntity(TempSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class MilliCelsiusSensorEntity(TempSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 100)


class VoltSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.VOLTAGE
    _attr_native_unit_of_measurement = UnitOfElectricPotential.VOLT
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0
    _attr_suggested_display_precision = 1


class MilliVoltSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.VOLTAGE
    _attr_native_unit_of_measurement = UnitOfElectricPotential.MILLIVOLT
    _attr_suggested_unit_of_measurement = UnitOfElectricPotential.VOLT
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 3


class CellVoltSensorEntity(MilliVoltSensorEntity):
    """One element of a cell voltage array, keyed as e.g. "bmsMaster.cellVol[0]"."""

    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_suggested_display_precision = 3

    def _adopt_json_key(self, key: str) -> str:
        if not self._device.flat_json():
            return key
        # Flat params hold "bmsMaster.cellVol" as one literal field name, so only
        # that name may be quoted; the index has to stay outside of the quotes.
        field, index = key.removesuffix("]").split("[")
        return f"'{field}'[{index}]"


class BeSensorEntity(BaseSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(struct.unpack("<I", struct.pack(">I", val))[0]))


class BeMilliVoltSensorEntity(BeSensorEntity):
    _attr_device_class = SensorDeviceClass.VOLTAGE
    _attr_native_unit_of_measurement = UnitOfElectricPotential.MILLIVOLT
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0


class DeciMilliVoltSensorEntity(MilliVoltSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class InMilliVoltSensorEntity(MilliVoltSensorEntity):
    _attr_icon = "mdi:transmission-tower-import"
    _attr_suggested_display_precision = 0


class OutMilliVoltSensorEntity(MilliVoltSensorEntity):
    _attr_icon = "mdi:transmission-tower-export"
    _attr_suggested_display_precision = 0


class DecivoltSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.VOLTAGE
    _attr_native_unit_of_measurement = UnitOfElectricPotential.VOLT
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class CentivoltSensorEntity(DecivoltSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class AmpSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.CURRENT
    _attr_native_unit_of_measurement = UnitOfElectricCurrent.AMPERE
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0


class MilliampSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.CURRENT
    _attr_native_unit_of_measurement = UnitOfElectricCurrent.MILLIAMPERE
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0


class DeciampSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.CURRENT
    _attr_native_unit_of_measurement = UnitOfElectricCurrent.AMPERE
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class WattsSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.POWER
    _attr_native_unit_of_measurement = UnitOfPower.WATT
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_default_value: Any = 0
    _attr_suggested_display_precision = 0

    def __init__(
        self,
        client,
        device,
        mqtt_key,
        title,
        enabled=True,
        auto_enable=False,
        diagnostic=None,
    ):
        super().__init__(
            client,
            device,
            mqtt_key,
            title,
            enabled,
            auto_enable,
            diagnostic,
        )
        self._energy_enabled = False
        self._energy_enabled_default = True

    def with_energy(self, enabled_default: bool = True):
        self._energy_enabled = True
        self._energy_enabled_default = enabled_default
        return self

    def energy_enabled(self):
        return self._energy_enabled

    def energy_sensor(self):
        if not self._energy_enabled:
            return None
        return IntegralEnergySensorEntity(self, self._energy_enabled_default)


class EnergySensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.ENERGY
    _attr_native_unit_of_measurement = UnitOfEnergy.WATT_HOUR
    _attr_state_class = SensorStateClass.TOTAL_INCREASING

    def _update_value(self, val: Any) -> bool:
        ival = int(val)
        if ival > 0:
            return super()._update_value(ival)
        else:
            return False


class EnergyStorageSensorEntity(BaseSensorEntity):
    _attr_device_class = SensorDeviceClass.ENERGY_STORAGE
    _attr_native_unit_of_measurement = UnitOfEnergy.WATT_HOUR
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_suggested_display_precision = 0


class StoredEnergyFromSocSensorEntity(EnergyStorageSensorEntity):
    """Stored energy (Wh) computed as full-pack-energy x SoC%.

    Some devices (e.g. the EcoFlow Stream family) report total pack energy in
    watt-hours (``cmsBattFullEnergy``) but not the currently stored energy.
    This derives it as ``full_energy_key x soc_key / 100`` from a single payload
    tick, giving a spec-correct ENERGY_STORAGE sensor while the percentage SoC
    keeps its own BATTERY entity.

    A synthetic ``mqtt_key`` is used so the computed entity's ``unique_id``
    cannot collide with any entity subscribing to the raw source keys (mirrors
    ``StreamPvWattsSensorEntity``).
    """

    _SYNTHETIC_KEY_PREFIX = "storedEnergy"

    def __init__(
        self,
        client,
        device,
        full_energy_key: str,
        soc_key: str,
        title: str,
        enabled: bool = True,
        auto_enable: bool = False,
    ) -> None:
        self._full_energy_key = full_energy_key
        self._soc_key = soc_key
        synthetic_key = f"{self._SYNTHETIC_KEY_PREFIX}_{full_energy_key}"
        super().__init__(client, device, synthetic_key, title, enabled, auto_enable)

    def _updated(self, data: dict[str, Any]) -> None:
        full_energy = data.get(self._full_energy_key)
        soc = data.get(self._soc_key)
        if full_energy is None or soc is None:
            # Let the upstream pipeline handle offline / default-value reset.
            super()._updated(data)
            return
        try:
            stored = float(full_energy) * float(soc) / 100.0
        except (TypeError, ValueError):
            return
        # Inject the computed value under our synthetic mqtt_key and let the
        # upstream _updated() do attribute mapping, auto-enable, _update_value
        # and the HA state write. Shallow-copy so sibling sensors reading the
        # same payload tick are unaffected.
        super()._updated({**data, self.mqtt_key: stored})


class CapacitySensorEntity(BaseSensorEntity):
    _attr_native_unit_of_measurement = "mAh"
    _attr_state_class = SensorStateClass.MEASUREMENT


class CumulativeCapacitySensorEntity(CapacitySensorEntity):
    _attr_state_class = SensorStateClass.TOTAL_INCREASING

    def _update_value(self, val: Any) -> bool:
        ival = int(val)
        if ival > 0:
            return super()._update_value(ival)
        else:
            return False


class DeciwattsSensorEntity(WattsSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class InWattsSensorEntity(WattsSensorEntity):
    _attr_icon = "mdi:transmission-tower-import"


class InWattsSolarSensorEntity(InWattsSensorEntity):
    _attr_icon = "mdi:solar-power"

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class InRawWattsSolarSensorEntity(InWattsSensorEntity):
    _attr_icon = "mdi:solar-power"


class InRawTotalWattsSolarSensorEntity(InRawWattsSolarSensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 1000)


class InRawWattsAltSensorEntity(InWattsSensorEntity):
    _attr_icon = "mdi:engine"


class OutWattsSensorEntity(WattsSensorEntity):
    _attr_icon = "mdi:transmission-tower-export"


class OutWattsDcSensorEntity(WattsSensorEntity):
    _attr_icon = "mdi:transmission-tower-export"

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class InVoltSensorEntity(VoltSensorEntity):
    _attr_icon = "mdi:transmission-tower-import"


class OutVoltSensorEntity(VoltSensorEntity):
    _attr_icon = "mdi:transmission-tower-export"


class InRawVoltSolarSensorEntity(VoltSensorEntity):
    _attr_icon = "mdi:solar-power"
    _attr_suggested_display_precision = 0


class InVoltSolarSensorEntity(VoltSensorEntity):
    _attr_icon = "mdi:solar-power"

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class OutVoltDcSensorEntity(VoltSensorEntity):
    _attr_icon = "mdi:transmission-tower-export"

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class OutAmpSensorEntity(AmpSensorEntity):
    _attr_icon = "mdi:transmission-tower-export"


class InAmpSensorEntity(AmpSensorEntity):
    _attr_icon = "mdi:transmission-tower-import"
    _attr_suggested_display_precision = 2

class InRawAmpSolarSensorEntity(AmpSensorEntity):
    _attr_icon = "mdi:solar-power"
    _attr_suggested_display_precision = 2

class OutMilliampSensorEntity(MilliampSensorEntity):
    _attr_icon = "mdi:transmission-tower-export"


class InMilliampSensorEntity(MilliampSensorEntity):
    _attr_icon = "mdi:transmission-tower-import"


class InMilliampSolarSensorEntity(MilliampSensorEntity):
    _attr_icon = "mdi:solar-power"

    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) * 10)


class InEnergySensorEntity(EnergySensorEntity):
    _attr_icon = "mdi:transmission-tower-import"


class OutEnergySensorEntity(EnergySensorEntity):
    _attr_icon = "mdi:transmission-tower-export"


class InEnergySolarSensorEntity(InEnergySensorEntity):
    _attr_icon = "mdi:solar-power"


class _ResettingMixin(EnergySensorEntity):
    @override
    def _update_value(self, val: Any) -> bool:
        # Skip the "if val == 0: False" logic
        return super(EnergySensorEntity, self)._update_value(val)


class ResettingInEnergySensorEntity(_ResettingMixin, InEnergySensorEntity):
    pass


class ResettingInEnergySolarSensorEntity(_ResettingMixin, InEnergySolarSensorEntity):
    pass


class ResettingOutEnergySensorEntity(_ResettingMixin, OutEnergySensorEntity):
    pass


class FrequencySensorEntity(BaseSensorEntity):
    _attr_default_value: Any = 0
    _attr_device_class = SensorDeviceClass.FREQUENCY
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_native_unit_of_measurement = UnitOfFrequency.HERTZ
    _attr_state_class = SensorStateClass.MEASUREMENT


class DecihertzSensorEntity(FrequencySensorEntity):
    def _update_value(self, val: Any) -> bool:
        return super()._update_value(int(val) / 10)


class StatusSensorEntity(SensorEntity, EcoFlowAbstractDataEntity):  # type: ignore[misc]
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(
        self,
        client: EcoflowApiClient,
        device: BaseDevice,
        title: str = "Status",
        key: str = "status",
        poll_when_silent: bool = False,
        scheduled_refresh_sec: int | None = None,
    ):
        from .devices.status_tracker import OnlineStatus

        super().__init__(client, device, title, key)
        self._attr_force_update = False
        self._tracker = device.status_tracker
        self._prev_status: OnlineStatus | None = None
        self._poll_when_silent = poll_when_silent
        self._scheduled_refresh_sec = scheduled_refresh_sec
        self._last_poll = dt.utcnow().replace(year=2000, month=1, day=1, hour=0, minute=0, second=0)
        self._last_scheduled = dt.utcnow()
        self._poll_count = 0

        self._attrs = OrderedDict[str, Any]()
        self._attrs[ATTR_STATUS_SN] = self._device.device_info.sn
        self._attrs[ATTR_STATUS_DATA_LAST_UPDATE] = None
        self._attrs[ATTR_MQTT_CONNECTED] = None
        self._attrs[ATTR_STATUS_RECONNECTS] = 0
        if poll_when_silent or scheduled_refresh_sec is not None:
            self._attrs[ATTR_QUOTA_REQUESTS] = 0

    def _handle_coordinator_update(self) -> None:
        from .devices.status_tracker import OnlineStatus

        status = self._tracker.status
        changed = status != self._prev_status

        # Data can go quiet, or come back, while explicit signals keep the status unchanged
        if self._attrs[ATTR_STATUS_DATA_LAST_UPDATE] != self._format_age(self._tracker.last_data_time):
            changed = True

        if self._schedule_mqtt_reconnect():
            changed = True

        # Active polling when device goes silent
        if self._poll_when_silent and status == OnlineStatus.ASSUME_OFFLINE:  # noqa: SIM102
            if (dt.utcnow() - self._last_poll).total_seconds() >= self._tracker.assume_offline_sec:
                self.hass.async_create_background_task(
                    self._client.quota_all(self._device.device_info.sn),
                    f"get quota {self._device.device_info.sn}",
                )
                self._last_poll = dt.utcnow()
                self._poll_count += 1
                self._attrs[ATTR_QUOTA_REQUESTS] = self._poll_count
                changed = True

        # Scheduled periodic refresh regardless of status
        if self._scheduled_refresh_sec is not None:  # noqa: SIM102
            if (dt.utcnow() - self._last_scheduled).total_seconds() > self._scheduled_refresh_sec:
                self.hass.async_create_background_task(
                    self._client.quota_all(self._device.device_info.sn), "get quota"
                )
                self._last_scheduled = dt.utcnow()
                self._poll_count += 1
                self._attrs[ATTR_QUOTA_REQUESTS] = self._poll_count
                _LOGGER.debug("Reload quota for device %s", self._device.device_info.sn)
                changed = True

        if changed:
            self._prev_status = status
            if status.online is not None or self._device.device_data.options.verbose_status_mode:
                self._attr_native_value = status.label
                self._actualize_attributes()
                self.schedule_update_ha_state()

    def _schedule_mqtt_reconnect(self) -> bool:
        reconnect_count = self._client.schedule_mqtt_reconnect()
        if reconnect_count is None:
            return False

        self._attrs[ATTR_STATUS_RECONNECTS] = reconnect_count
        self.hass.async_create_background_task(
            self._async_reconnect_mqtt(),
            f"reconnect ecoflow mqtt {self._device.device_info.sn}",
        )
        return True

    async def _async_reconnect_mqtt(self) -> None:
        await self.hass.async_add_executor_job(self._client.mqtt_client.reconnect)

    def _format_age(self, timestamp: datetime | None) -> str | None:
        if timestamp is None:
            return None
        age = (dt.utcnow() - timestamp).total_seconds()
        if age < self._tracker.assume_offline_sec:
            return f"< {self._tracker.assume_offline_sec} sec"
        return str(timestamp)

    def _actualize_attributes(self):
        self._attrs[ATTR_STATUS_DATA_LAST_UPDATE] = self._format_age(self._tracker.last_data_time)
        self._attrs[ATTR_STATUS_LAST_UPDATE] = self._format_age(self._tracker._explicit_status_last_time)
        if self._device.device_data.options.verbose_status_mode:
            self._attrs[ATTR_STATUS_UPDATES] = self._tracker._explicit_status_count
            self._attrs[ATTR_DATA_UPDATES] = self._tracker._data_received_count
        self._attrs[ATTR_MQTT_CONNECTED] = self._client.mqtt_client.is_connected()
        self._attrs[ATTR_STATUS_RECONNECTS] = self._client.mqtt_reconnect_count

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        return self._attrs


class QuotaStatusSensorEntity(StatusSensorEntity):
    """StatusSensorEntity that polls quota when device goes silent."""

    def __init__(
        self,
        client: EcoflowApiClient,
        device: BaseDevice,
        title: str = "Status",
        key: str = "status",
    ):
        super().__init__(client, device, title, key, poll_when_silent=True)


class QuotaScheduledStatusSensorEntity(QuotaStatusSensorEntity):
    """QuotaStatusSensorEntity with additional periodic scheduled refresh.

    Caveat: the scheduled refresh fetches values via a periodic HTTP (quota)
    call. The quota endpoint keeps returning the last known values even when
    the device is offline, so a successful poll does not prove the device is
    actually online — the data may be stale/cached server-side.
    """

    def __init__(
        self,
        client: EcoflowApiClient,
        device: BaseDevice,
        reload_delay: int = 3600,
        title: str = "Status (Scheduled)",
        key: str = "status.scheduled",
    ):
        super().__init__(client, device, title, key)
        self._scheduled_refresh_sec = reload_delay


class IntegralEnergySensorEntity(IntegrationSensor):
    _attr_device_class = SensorDeviceClass.ENERGY
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_native_unit_of_measurement = UnitOfEnergy.KILO_WATT_HOUR
    _attr_state_class = SensorStateClass.TOTAL_INCREASING
    _attr_entity_registry_visible_default = False

    def __init__(self, base: WattsSensorEntity, enabled_default: bool = True):
        version_kwargs: dict[str, Any] = {}
        if _INTEGRATION_SENSOR_TAKES_HASS:
            version_kwargs["hass"] = base.coordinator.hass
        if _INTEGRATION_SENSOR_TAKES_DEVICE_CLASS:
            version_kwargs["device_class"] = SensorDeviceClass.ENERGY
        super().__init__(
            **version_kwargs,
            integration_method="left",
            name=self._energy_name(base),
            round_digits=4,
            source_entity=base.entity_id,
            unique_id=f"{base._attr_unique_id}_energy",
            unit_prefix="k",
            unit_time=UnitOfTime.HOURS,
            max_sub_interval=timedelta(seconds=60),
        )
        self.device_info = base.device_info
        self._base = base
        self._attr_entity_registry_enabled_default = enabled_default and base.enabled_default
        # Optional per-device throttle (seconds; 0 = off). The integral still advances on every source
        # update; only the reported total is held back, so the recorder stores at most one row per
        # interval instead of one per MQTT frame. Energy is never dropped: each reported value is the
        # full running total, and the restore data below always carries the live integral.
        self._report_interval = base._device.device_data.options.energy_update_interval
        self._reported_value: Decimal | None = None
        self._reported_at = 0.0

    def _integral_value(self) -> Decimal | None:
        return super().native_value

    @property
    @override
    def native_value(self) -> Decimal | None:
        value = self._integral_value()
        if self._report_interval <= 0 or value is None:
            return value
        now = time.monotonic()
        if self._reported_value is None or now - self._reported_at >= self._report_interval:
            self._reported_value, self._reported_at = value, now
        return self._reported_value

    @property
    @override
    def extra_restore_state_data(self) -> IntegrationSensorExtraStoredData:
        # Persist the live integral, not the held-back reported value, so a restart loses nothing.
        # The parent reads native_value, which would advance the throttle without a state write.
        held = self._reported_value, self._reported_at
        data = super().extra_restore_state_data
        self._reported_value, self._reported_at = held
        data.native_value = self._integral_value()
        return data

    @staticmethod
    def _energy_name(base: WattsSensorEntity) -> str:
        # "X Power" -> "X Energy". Only the trailing word: a label like "Power I/O Port Input
        # Power" or a circuit named "Range Hood Power Test" keeps its inner "Power". Titles that
        # don't end in it ("AC Output Power L1") keep the plain word swap.
        title = base.title()
        suffix = f" {const.POWER}"
        if title.endswith(suffix):
            title = title.removesuffix(suffix) + f" {const.ENERGY}"
        else:
            title = title.replace(const.POWER, const.ENERGY)
        return f"{base._device.device_info.name} {title}"

    @property
    @override
    def name(self) -> str:
        # Derived from the source on every state write, so a source whose title can change at
        # runtime (e.g. an app-side circuit rename) renames its energy sensor too.
        return self._energy_name(self._base)


class SolarPowerSensorEntity(WattsSensorEntity):
    _attr_entity_category = None
    _attr_suggested_display_precision = 1
    _attr_icon = "mdi:solar-power"


class SolarAmpSensorEntity(AmpSensorEntity):
    _attr_suggested_display_precision = 1
    _attr_icon = "mdi:current-dc"


class SystemPowerSensorEntity(WattsSensorEntity):
    _attr_entity_category = None
    _attr_suggested_display_precision = 1


# Code based on HA's native MinMaxSensor helper sensor for combining multiple sensors with math operations
class WattsDifferenceSensorEntity(SensorEntity, EcoFlowAbstractDataEntity):
    """Sensor to calculate power consumed as output minus input power for Energy panel."""

    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_device_class = SensorDeviceClass.POWER
    _attr_native_unit_of_measurement = UnitOfPower.WATT
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_should_poll = False

    def __init__(
        self,
        client: EcoflowApiClient,
        device: BaseDevice,
        title: str,
        input: InWattsSensorEntity,
        output: OutWattsSensorEntity,
    ):
        super().__init__(client, device, title, re.sub(r"[^a-zA-Z0-9-]", "_", title.lower()))

        self._output_sensor = output
        self._input_sensor = input
        self._difference: float | None = None
        self._states: dict[str, float | str] = {}

    async def async_added_to_hass(self) -> None:
        """Handle added to Hass."""
        source_entity_ids = [
            self._input_sensor.entity_id,
            self._output_sensor.entity_id,
        ]
        self.async_on_remove(
            async_track_state_change_event(
                self.hass,
                source_entity_ids,
                self._async_difference_sensor_state_listener,
            )
        )

        # Replay current state of source entities
        for entity_id in source_entity_ids:
            state = self.hass.states.get(entity_id)
            state_event: Event[EventStateChangedData] = Event(
                "", {"entity_id": entity_id, "new_state": state, "old_state": None}
            )
            self._async_difference_sensor_state_listener(state_event, update_state=False)

        self._calc_difference()

    @property
    def native_value(self) -> float | None:
        """Return the state of the sensor."""
        value: float | None = self._difference
        return value

    @callback
    def _async_difference_sensor_state_listener(
        self, event: Event[EventStateChangedData], update_state: bool = True
    ) -> None:
        """Handle the sensor state changes."""
        new_state = event.data["new_state"]
        entity = event.data["entity_id"]

        if (
            new_state is None
            or new_state.state is None
            or new_state.state
            in [
                STATE_UNKNOWN,
                STATE_UNAVAILABLE,
            ]
        ):
            self._states[entity] = STATE_UNKNOWN
            if not update_state:
                return

            self._calc_difference()
            self.async_write_ha_state()
            return

        try:
            self._states[entity] = float(new_state.state)
        except ValueError:
            _LOGGER.warning("Unable to store state. Only numerical states are supported")

        if not update_state:
            return

        self._calc_difference()
        self.async_write_ha_state()

    @callback
    def _calc_difference(self) -> None:
        """Calculate the difference."""
        input_val = self._states.get(self._input_sensor.entity_id)
        output_val = self._states.get(self._output_sensor.entity_id)
        if input_val is None or output_val is None or input_val is STATE_UNKNOWN or output_val is STATE_UNKNOWN:
            self._difference = None
            return
        self._difference = float(output_val) - float(input_val)        
