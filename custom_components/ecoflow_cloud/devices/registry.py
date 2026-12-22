from collections import OrderedDict
from typing import Type

from custom_components.ecoflow_cloud.devices import BaseDevice, DiagnosticDevice

from custom_components.ecoflow_cloud.devices.internal import (
    alternator as internal_alternator,
    delta2 as internal_delta2,
    delta2_max as internal_delta2_max,
    delta3 as internal_delta3,
    delta3_1500 as internal_delta3_1500,
    delta3_air_1000 as internal_delta3_air_1000,
    delta3_classic as internal_delta3_classic,
    delta3_plus as internal_delta3_plus,
    delta_max as internal_delta_max,
    delta_mini as internal_delta_mini,
    delta_pro as internal_delta_pro,
    delta_pro_3 as internal_delta_pro_3,
    delta_pro_ultra_x as internal_delta_pro_ultra_x,
    glacier as internal_glacier,
    glacier_classic as internal_glacier_classic,
    ocean_pro as internal_ocean_pro,
    powerstream as internal_powerstream,
    river2 as internal_river2,
    river2_max as internal_river2_max,
    river2_pro as internal_river2_pro,
    river3 as internal_river3,
    river_max as internal_river_max,
    river_mini as internal_river_mini,
    river_pro as internal_river_pro,
    smart_home_panel_3 as internal_smart_home_panel_3,
    smart_meter as internal_smart_meter,
    smart_generator as internal_smart_generator,
    smart_plug as internal_smart_plug,
    stream_ac as internal_stream_ac,
    stream_ac_5000 as internal_stream_ac_5000,
    stream_microinverter as internal_stream_microinverter,
    wave2 as internal_wave2,
    wave3 as internal_wave3,
)
from custom_components.ecoflow_cloud.devices.public import (
    delta2 as public_delta2,
    delta2_max as public_delta2_max,
    # delta3 as public_delta3,
    delta3_max_plus as public_delta3_max_plus,
    delta_max as public_delta_max,
    delta_pro as public_delta_pro,
    delta_pro_3 as public_delta_pro_3,
    delta_pro_ultra as public_delta_pro_ultra,
    powerkit as public_powerkit,
    powerstream as public_powerstream,
    # river2 as public_river2,
    # river2_max as public_river2_max,
    river2_pro as public_river2_pro,
    smart_home_panel as public_smart_home_panel,
    smart_home_panel_2 as public_smart_home_panel_2,
    smart_meter as public_smart_meter,
    smart_plug as public_smart_plug,
    stream_ac as public_stream_ac,
    stream_microinverter as public_stream_microinverter,
    wave2 as public_wave2,
    powerocean as public_powerocean,
)

devices: OrderedDict[str, Type[BaseDevice]] = OrderedDict[str, Type[BaseDevice]](
    {
        "ALTERNATOR": internal_alternator.Alternator,
        "DELTA_2": internal_delta2.Delta2,
        "DELTA_3": internal_delta3.Delta3,
        "DELTA_3_PLUS": internal_delta3_plus.Delta3Plus,
        "DELTA_3_CLASSIC": internal_delta3_classic.Delta3Classic,
        "DELTA_3_1500": internal_delta3_1500.Delta31500,
        "DELTA_3_AIR_1000": internal_delta3_air_1000.Delta3Air1000,
        "DELTA_3_MAX_PLUS": internal_delta3.Delta3,
        "RIVER_2": internal_river2.River2,
        "RIVER_2_MAX": internal_river2_max.River2Max,
        "RIVER_2_PRO": internal_river2_pro.River2Pro,
        "RIVER_3": internal_river3.River3,
        "RIVER_3_PLUS": internal_river3.River3,
        "DELTA_PRO": internal_delta_pro.DeltaPro,
        "DELTA_PRO_3": internal_delta_pro_3.DeltaPro3,
        "DELTA_PRO_ULTRA_X": internal_delta_pro_ultra_x.DeltaProUltraX,
        "SMART_HOME_PANEL_3": internal_smart_home_panel_3.SmartHomePanel3,
        # OCEAN Pro is two devices on two MQTT streams; the user selects the
        # matching type per serial number in the manual (app-API) flow.
        "OCEAN_SMART_PANEL": internal_ocean_pro.OceanPanel,      # HR61 — circuits
        "OCEAN_PRO": internal_ocean_pro.OceanProInverter,        # HR51 — solar/battery
        "RIVER_MAX": internal_river_max.RiverMax,
        "RIVER_PRO": internal_river_pro.RiverPro,
        "RIVER_MINI": internal_river_mini.RiverMini,
        "DELTA_MINI": internal_delta_mini.DeltaMini,
        "DELTA_MAX": internal_delta_max.DeltaMax,
        "DELTA_2_MAX": internal_delta2_max.Delta2Max,
        "POWERSTREAM": internal_powerstream.PowerStream,
        "GLACIER": internal_glacier.Glacier,
        "GLACIER_CLASSIC": internal_glacier_classic.GlacierClassic,
        "WAVE_2": internal_wave2.Wave2,
        "WAVE_3": internal_wave3.Wave3,
        "SMART_METER": internal_smart_meter.SmartMeter,
        "SMART_PLUG": internal_smart_plug.SmartPlug,
        "SMART_GENERATOR": internal_smart_generator.SmartGenerator,
        "STREAM_AC": internal_stream_ac.StreamAC,
        # Distinct telemetry schema from the rest of the Stream family -- see
        # devices/internal/stream_ac_5000.py. Not an alias of STREAM_AC.
        "STREAM_AC_5000": internal_stream_ac_5000.StreamAC5000,
        "STREAM_PRO": internal_stream_ac.StreamAC,
        "STREAM_ULTRA": internal_stream_ac.StreamAC,
        "STREAM_ULTRA_X": internal_stream_ac.StreamAC,
        "STREAM_MICROINVERTER": internal_stream_microinverter.StreamMicroinverter,
        "DIAGNOSTIC": DiagnosticDevice,
    }
)

device_by_product: OrderedDict[str, Type[BaseDevice]] = OrderedDict[str, Type[BaseDevice]](
    {
        "DELTA Max": public_delta_max.DeltaMax,
        "DELTA Pro": public_delta_pro.DeltaPro,
        "DELTA Pro Ultra": public_delta_pro_ultra.DeltaProUltra,
        "DELTA 2": public_delta2.Delta2,
        "DELTA 2 Max": public_delta2_max.Delta2Max,
        # "DELTA 3": public_delta3.Delta3,
        # "RIVER 2": public_river2.River2,
        # "RIVER 2 Max": public_river2_max.River2Max,
        "RIVER 2 Pro": public_river2_pro.River2Pro,
        "Smart Plug": public_smart_plug.SmartPlug,
        "PowerStream": public_powerstream.PowerStream,
        "WAVE 2": public_wave2.Wave2,
        "Delta Pro 3": public_delta_pro_3.DeltaPro3,
        "DELTA 3 Max Plus": public_delta3_max_plus.Delta3MaxPlus,
        "Power Kits": public_powerkit.PowerKit,
        "Smart Meter": public_smart_meter.SmartMeter,
        # Stream Series: keep batteries grouped, microinverter separate.
        # (Canonicalizes any "Stream *" variant, including Stream Ultra X, via
        # _canonicalize_product_name below.)
        "Stream Battery": public_stream_ac.StreamAC,
        "Stream Microinverter": public_stream_microinverter.StreamMicroinveter,
        "Smart Home Panel": public_smart_home_panel.SmartHomePanel,
        "Smart Home Panel 2": public_smart_home_panel_2.SmartHomePanel2,
        "Power Ocean": public_powerocean.PowerOcean,
        "Diagnostic": DiagnosticDevice,
    }
)

device_support_sub_devices = ["Power Kits"]


def _canonicalize_product_name(product_name: str) -> str:
    """Return a canonical product name key used in `device_by_product`.

    EcoFlow product names vary across regions/app versions (e.g. "Stream AC Pro",
    "Stream Max"). For the integration we treat most Stream batteries as the same
    device class, so we canonicalize unknown Stream-* variants to an existing key.
    """

    name = (product_name or "").strip()
    if not name:
        return name

    lowered = name.casefold()

    # Stream family heuristic: keep Stream Microinverter distinct.
    if lowered.startswith("stream"):
        if "microinverter" in lowered:
            return "Stream Microinverter" if "Stream Microinverter" in device_by_product else name
        # Any other Stream battery-like variant falls back to Stream Battery.
        if "Stream Battery" in device_by_product:
            return "Stream Battery"

    # Exact match next.
    if name in device_by_product:
        return name

    # Case-insensitive exact match fallback.
    for known in device_by_product:
        if known.casefold() == lowered:
            return known

    return name


def device_class_for_product_name(product_name: str) -> Type[BaseDevice] | None:
    """Resolve a Home Assistant device class from an EcoFlow product name."""

    canonical = _canonicalize_product_name(product_name)
    return device_by_product.get(canonical)


def canonical_product_name(product_name: str) -> str:
    """Public helper to normalize EcoFlow productName strings."""

    return _canonicalize_product_name(product_name)
