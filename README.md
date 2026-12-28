# EcoFlow Cloud Integration for Home Assistant
[![GitHub release](https://img.shields.io/github/release/tolwi/hassio-ecoflow-cloud?include_prereleases=&sort=semver&color=blue)](https://github.com/tolwi/hassio-ecoflow-cloud/releases/)
[![issues - hassio-ecoflow-cloud](https://img.shields.io/github/issues/tolwi/hassio-ecoflow-cloud)](https://github.com/tolwi/hassio-ecoflow-cloud/issues)
[![GH-code-size](https://img.shields.io/github/languages/code-size/tolwi/hassio-ecoflow-cloud?color=red)](https://github.com/tolwi/hassio-ecoflow-cloud)
[![GH-last-commit](https://img.shields.io/github/last-commit/tolwi/hassio-ecoflow-cloud?style=flat-square)](https://github.com/tolwi/hassio-ecoflow-cloud/commits/main)
[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://github.com/hacs/integration)
[![HACS validation](https://github.com/tolwi/hassio-ecoflow-cloud/workflows/Validate%20with%20hassfest%20and%20HACS/badge.svg)](https://github.com/tolwi/hassio-ecoflow-cloud/actions?query=workflow:"Validate%20with%20hassfest%20and%20HACS")

Inspired by [hassio-ecoflow](https://github.com/vwt12eh8/hassio-ecoflow) and [ecoflow-mqtt-prometheus-exporter](https://github.com/berezhinskiy/ecoflow-mqtt-prometheus-exporter) this integration uses EcoFlow MQTT Broker `mqtt.ecoflow.com` to monitor and control the device.

## Installation

### HACS installation
The quickest way to install this integration is via [HACS](https://github.com/hacs/integration) by clicking the button below:

[![Add to HACS via My Home Assistant](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=tolwi&repository=hassio-ecoflow-cloud&category=Integration)

1. Click above to install as a custom repository via HACS
2. Restart Home Assistant
3. Once restart is done, use `Add Integration` → `EcoflowCloud`.

### 🌍 Regional API Hosts (Important for European Users)
EcoFlow strictly separates accounts by region. If you encounter the error `Account doesn't exist or incorrect password` during the integration setup, verify your `api_host` setting:
- **Global / US:** `api.ecoflow.com` (Default)
- **Europe:** `api-e.ecoflow.com`

### Manual installation options
- Install as a [custom repository](https://github.com/tolwi/hassio-ecoflow-cloud) via [HACS](https://github.com/hacs/integration)
- Manually download and extract to the custom_components directory

Restart Home Assistant. Once restart is done, use `Add Integration` → `EcoflowCloud`.

## Device Management
For information on how to add, remove, and configure devices, please refer to the [Device Management Documentation](docs/device_management.md).

OCEAN Pro (US): read-only, private API. Add both serials, the panel (HR61) as OCEAN_SMART_PANEL and the inverter (HR51) as OCEAN_PRO.

## Example dashboards
Ready-to-paste Lovelace examples live in [docs/dashboards](docs/dashboards/README.md).
Currently: OCEAN Pro (US) with its OCEAN Smart Electrical Panel 40.

## EcoFlow API modes

The integration supports two EcoFlow cloud API modes. They expose different data,
so the same physical device can have different entities depending on the mode
selected during setup.

- `private_api` uses the same internal cloud endpoints as the EcoFlow app. It
  usually exposes more telemetry and controls, but it is unofficial and can
  change when EcoFlow updates app-side protocols.
- `public_api` uses EcoFlow's public developer API. It is the safer default when
  the device is supported there, but it can expose fewer fields, update some
  values on a schedule, or report aggregate values differently from the app.

If an entity is missing or behaves differently from the EcoFlow app, first check
the device section below for the API mode you configured. When reporting a bug,
include the API mode, device model, firmware version, and a diagnostic download
from Home Assistant.

## Disclaimers

⚠️ Originally developed for personal use without a goal to cover all available device attributes

## Current state
### Devices available with private_api
<details><summary> ALTERNATOR <i>(sensors: 17, switches: 1, sliders: 4, selects: 1)</i> </summary>
<p>

*Sensors*
- Alternator In Power
- Station Power
- Alternator Rated Power  _(disabled)_
- Charging Power Limit  _(disabled)_
- Station Battery Charge
- Discharge Remaining Time
- Charge Remaining Time
- Car Battery Voltage
- Alternator Temperature
- WiFi Signal Strength  _(disabled)_
- Alternator Status Code  _(disabled)_
- Operation Mode  _(disabled)_
- Charge Current Limit  _(disabled)_
- Reverse Charge Current Limit  _(disabled)_
- Charge Current Max  _(disabled)_
- Reverse Charge Current Max  _(disabled)_
- Status

*Switches*
- Charging Enabled

*Sliders (numbers)*
- Charge Current Limit
- Reverse Charge Current Limit
- Car Battery Start Voltage
- Extension Cable Length

*Selects*
- Operation Mode

</p></details>

<details><summary> DELTA_2 <i>(sensors: 47, switches: 8, sliders: 6, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- AC In Volts
- AC Out Volts
- Solar In Power (energy:  _[Device Name]_ Solar In Energy)
- DC Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Slave Battery Level  _(auto)_
- Slave Design Capacity  _(disabled)_
- Slave Full Capacity  _(disabled)_
- Slave Remain Capacity  _(disabled)_
- Slave State of Health
- Slave Battery Temperature  _(auto)_
- Slave Min Cell Temperature  _(disabled)_
- Slave Max Cell Temperature  _(disabled)_
- Slave Battery Volts  _(disabled)_
- Slave Min Cell Volts  _(disabled)_
- Slave Max Cell Volts  _(disabled)_
- Slave Cycles  _(auto)_
- Slave In Power  _(auto)_
- Slave Out Power  _(auto)_
- Status

*Switches*
- Beeper
- USB Enabled
- AC Always On
- Prio Solar Charging
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

*Selects*
- DC (12V) Charge Current
- Screen Timeout
- Unit Timeout
- AC Timeout
- DC (12V) Timeout

</p></details>

<details><summary> DELTA_3 <i>(sensors: 32, switches: 8, sliders: 5, selects: 7)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Power
- Solar In Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- DC Out Power
- Type-C (1) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- PCS DC Temperature
- PCS AC Temperature
- Battery Temperature
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cycles
- Solar In Energy
- Status

*Switches*
- Beeper
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- USB Enabled
- AC Always On
- Backup Reserve Enabled
- Grid Bypass

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level
- Backup Reserve SOC

*Selects*
- DC (12V) Charge Current
- Energy Strategy
- AC Charging Mode
- Screen Timeout
- Unit Timeout
- AC Timeout
- DC (12V) Timeout

</p></details>

<details><summary> DELTA_3_PLUS <i>(sensors: 36, switches: 8, sliders: 5, selects: 7)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Power
- Solar In Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- DC Out Power
- Type-C (1) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- PCS DC Temperature
- PCS AC Temperature
- Battery Temperature
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cycles
- Solar In Energy
- Status
- Solar Input Power (MPPT 2)
- Solar Input Voltage (MPPT 2)
- Solar Input Current (MPPT 2)
- Solar PV Temperature (MPPT 2)

*Switches*
- Beeper
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- USB Enabled
- AC Always On
- Backup Reserve Enabled
- Grid Bypass

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level
- Backup Reserve SOC

*Selects*
- DC (12V) Charge Current
- Energy Strategy
- AC Charging Mode
- Screen Timeout
- Unit Timeout
- AC Timeout
- DC (12V) Timeout

</p></details>

<details><summary> DELTA_3_CLASSIC <i>(sensors: 32, switches: 8, sliders: 5, selects: 6)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Power
- Solar In Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- DC Out Power
- Type-C (1) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- PCS DC Temperature
- PCS AC Temperature
- Battery Temperature
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cycles
- Solar In Energy
- Status

*Switches*
- Beeper
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- USB Enabled
- AC Always On
- Backup Reserve Enabled
- Grid Bypass

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level
- Backup Reserve SOC

*Selects*
- Energy Strategy
- AC Charging Mode
- Screen Timeout
- Unit Timeout
- AC Timeout
- DC (12V) Timeout

</p></details>

<details><summary> DELTA_3_1500 <i>(sensors: 44, switches: 9, sliders: 4, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- AC In Volts
- AC Out Volts
- Solar In Power (energy:  _[Device Name]_ Solar In Energy)
- DC Out Power
- Type-C (1) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Slave Battery Level  _(auto)_
- Slave Design Capacity  _(disabled)_
- Slave Full Capacity  _(disabled)_
- Slave Remain Capacity  _(disabled)_
- Slave State of Health
- Slave Battery Temperature  _(auto)_
- Slave Min Cell Temperature  _(disabled)_
- Slave Max Cell Temperature  _(disabled)_
- Slave Battery Volts  _(disabled)_
- Slave Min Cell Volts  _(disabled)_
- Slave Max Cell Volts  _(disabled)_
- Slave Cycles  _(auto)_
- Slave In Power  _(auto)_
- Slave Out Power  _(auto)_
- Status

*Switches*
- Beeper
- USB Enabled
- AC Always On
- Prio Solar Charging
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled
- Grid Bypass

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level
- AC Charging Power

*Selects*
- DC (12V) Charge Current
- Screen Timeout
- Unit Timeout
- AC Timeout
- DC (12V) Timeout

</p></details>

<details><summary> DELTA_3_AIR_1000 <i>(sensors: 30, switches: 4, sliders: 4, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Power
- Solar In Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Type-C Out Power
- USB Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- PCS DC Temperature
- PCS AC Temperature
- Battery Temperature
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cycles
- Solar In Energy
- Status

*Switches*
- AC Enabled
- X-Boost Enabled
- Output Port Memory
- High-Sensitivity UPS Mode

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Screen Brightness

*Selects*
- AC Charging Mode
- Screen Timeout
- Unit Timeout
- AC Timeout
- Car Input Current

</p></details>

<details><summary> DELTA_3_MAX_PLUS <i>(sensors: 32, switches: 8, sliders: 5, selects: 7)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Power
- Solar In Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- DC Out Power
- Type-C (1) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- PCS DC Temperature
- PCS AC Temperature
- Battery Temperature
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cycles
- Solar In Energy
- Status

*Switches*
- Beeper
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- USB Enabled
- AC Always On
- Backup Reserve Enabled
- Grid Bypass

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level
- Backup Reserve SOC

*Selects*
- DC (12V) Charge Current
- Energy Strategy
- AC Charging Mode
- Screen Timeout
- Unit Timeout
- AC Timeout
- DC (12V) Timeout

</p></details>

<details><summary> RIVER_2 <i>(sensors: 47, binary_sensors: 1, switches: 9, sliders: 5, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Battery Level  _(disabled)_
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Level  _(disabled)_
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Current
- Solar In Voltage
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- AC In Volts
- AC Out Volts
- Type-C In Power
- Solar In Power (energy:  _[Device Name]_ Solar In Energy)
- DC Out Power
- Type-C Out Power
- USB Out Power
- DC Mode
- MPPT Fault
- BMS Error Code  _(disabled)_
- BMS Fault  _(disabled)_
- Inverter Error Code  _(disabled)_
- PD Error Code  _(disabled)_
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- Inv Out Temperature
- Cycles
- Cycles  _(disabled)_
- Battery Temperature
- Battery Temperature  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Status

*Binary sensors*
- AC Slow Charging  _(disabled)_

*Switches*
- AC Enabled
- AC Enabled
- AC Always On
- AC Always On
- X-Boost Enabled
- X-Boost Enabled
- DC (12V) Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level

*Selects*
- DC (12V) Charge Current
- DC Mode
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> RIVER_2_MAX <i>(sensors: 34, switches: 5, sliders: 4, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Current
- Solar In Voltage
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- AC In Volts
- AC Out Volts
- Type-C In Power
- Solar In Power (energy:  _[Device Name]_ Solar In Energy)
- DC Out Power
- Type-C Out Power
- USB Out Power
- DC Mode
- MPPT Fault
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Status

*Switches*
- AC Enabled
- AC Always On
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level

*Selects*
- DC (12V) Charge Current
- DC Mode
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> RIVER_2_PRO <i>(sensors: 34, switches: 4, sliders: 4, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- AC In Volts
- AC Out Volts
- Type-C In Power
- Solar In Current
- Solar In Voltage
- Solar In Power (energy:  _[Device Name]_ Solar In Energy)
- DC Out Power
- Type-C Out Power
- USB Out Power
- DC Mode
- MPPT Fault
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Status

*Switches*
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level

*Selects*
- DC (12V) Charge Current
- DC Mode
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> RIVER_3 <i>(sensors: 68, switches: 6, sliders: 4, selects: 6)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Power
- Solar In Current
- AC In Power
- AC Out Power
- AC In Volts
- DC Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power  _(auto)_
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- PCS DC Temperature
- PCS AC Temperature
- Battery Temperature
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cycles
- AC Output Energy
- AC Input Energy
- Solar In Energy
- DC 12V Output Energy  _(disabled)_
- Type-C Output Energy  _(disabled)_
- USB-A Output Energy  _(disabled)_
- Calendar State of Health
- Cycle State of Health
- Cell Voltage Min
- Cell Voltage Max
- Cell Voltage Difference
- Battery Pack Volts  _(disabled)_
- AC Out Volts
- AC Out Frequency
- AC Output Power Limit  _(disabled)_
- Quiet Charging Power  _(disabled)_
- Ambient Temperature
- BMS MOSFET Temperature  _(disabled)_
- Fan Level
- Battery Full Capacity  _(disabled)_
- Battery Remaining Capacity  _(disabled)_
- Error Code
- Status
- Slave 1 Battery Level  _(auto)_
- Slave 1 Battery Level (Precise)  _(disabled)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 State of Health  _(auto)_
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 Min Cell Temperature  _(disabled)_
- Slave 1 Max Cell Temperature  _(disabled)_
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Cycles  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_

*Switches*
- Beeper
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- AC Always On
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level

*Selects*
- DC (12V) Charge Current
- DC Mode
- Screen Timeout
- Unit Timeout
- AC Timeout
- LED Mode

</p></details>

<details><summary> RIVER_3_PLUS <i>(sensors: 68, switches: 6, sliders: 4, selects: 6)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Solar In Power
- Solar In Current
- AC In Power
- AC Out Power
- AC In Volts
- DC Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power  _(auto)_
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- PCS DC Temperature
- PCS AC Temperature
- Battery Temperature
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cycles
- AC Output Energy
- AC Input Energy
- Solar In Energy
- DC 12V Output Energy  _(disabled)_
- Type-C Output Energy  _(disabled)_
- USB-A Output Energy  _(disabled)_
- Calendar State of Health
- Cycle State of Health
- Cell Voltage Min
- Cell Voltage Max
- Cell Voltage Difference
- Battery Pack Volts  _(disabled)_
- AC Out Volts
- AC Out Frequency
- AC Output Power Limit  _(disabled)_
- Quiet Charging Power  _(disabled)_
- Ambient Temperature
- BMS MOSFET Temperature  _(disabled)_
- Fan Level
- Battery Full Capacity  _(disabled)_
- Battery Remaining Capacity  _(disabled)_
- Error Code
- Status
- Slave 1 Battery Level  _(auto)_
- Slave 1 Battery Level (Precise)  _(disabled)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 State of Health  _(auto)_
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 Min Cell Temperature  _(disabled)_
- Slave 1 Max Cell Temperature  _(disabled)_
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Cycles  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_

*Switches*
- Beeper
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- AC Always On
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level

*Selects*
- DC (12V) Charge Current
- DC Mode
- Screen Timeout
- Unit Timeout
- AC Timeout
- LED Mode

</p></details>

<details><summary> DELTA_PRO <i>(sensors: 97, switches: 6, sliders: 6, selects: 4)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Battery Level (Precise)  _(disabled)_
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Level (Precise)  _(disabled)_
- Total In Power
- Total Out Power
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar In Power
- Solar In Voltage
- Solar In Current
- DC Out Power
- DC Out Voltage
- DC Car Out Power
- DC Anderson Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Main Battery Current  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Cell Voltage Difference  _(disabled)_
- Cell 1 Voltage  _(disabled)_
- Cell 2 Voltage  _(disabled)_
- Cell 3 Voltage  _(disabled)_
- Cell 4 Voltage  _(disabled)_
- Cell 5 Voltage  _(disabled)_
- Cell 6 Voltage  _(disabled)_
- Cell 7 Voltage  _(disabled)_
- Cell 8 Voltage  _(disabled)_
- Cell 9 Voltage  _(disabled)_
- Cell 10 Voltage  _(disabled)_
- Cell 11 Voltage  _(disabled)_
- Cell 12 Voltage  _(disabled)_
- Cell 13 Voltage  _(disabled)_
- Cell 14 Voltage  _(disabled)_
- Cell 15 Voltage  _(disabled)_
- Balance State  _(disabled)_
- Inverter Error Code  _(disabled)_
- PD Error Code  _(disabled)_
- BMS Error Code  _(disabled)_
- BMS All Error Code  _(disabled)_
- BMS Fault  _(disabled)_
- BMS All Fault  _(disabled)_
- MPPT Fault Code  _(disabled)_
- Overload State  _(disabled)_
- BMS Warning State  _(disabled)_
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Slave 1 Battery Level  _(auto)_
- Slave 1 Battery Level (Precise)  _(disabled)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 State of Health
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_
- Slave 2 Battery Level  _(auto)_
- Slave 2 Battery Level (Precise)  _(disabled)_
- Slave 2 Design Capacity  _(disabled)_
- Slave 2 Full Capacity  _(disabled)_
- Slave 2 Remain Capacity  _(disabled)_
- Slave 2 State of Health
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Battery Current  _(disabled)_
- Slave 2 Battery Volts  _(disabled)_
- Slave 2 Min Cell Volts  _(disabled)_
- Slave 2 Max Cell Volts  _(disabled)_
- Slave 2 Battery Current  _(disabled)_
- Slave 2 Battery Temperature  _(auto)_
- Slave 2 In Power  _(auto)_
- Slave 2 Out Power  _(auto)_
- Slave 1 Cycles  _(disabled)_
- Slave 2 Cycles  _(disabled)_
- Status

*Switches*
- Beeper
- DC (12V) Enabled
- AC Enabled
- X-Boost Enabled
- AC Always On
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

*Selects*
- DC (12V) Charge Current
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> DELTA_PRO_3 <i>(sensors: 47, switches: 8, sliders: 4, selects: 4)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Cycles
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Main Battery Current  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Battery Temperature
- Charge Remaining Time
- Discharge Remaining Time
- Battery Level
- Total In Power
- Total Out Power
- AC In Power
- AC Out Power
- AC HV Output Power
- AC LV Output Power
- AC In Volts
- AC In Current
- 12V DC Output Power
- 24V DC Output Power
- 12V DC Output Voltage
- 24V DC Output Voltage
- Solar High Voltage Input Power
- Solar Low Voltage Input Power
- Solar HV Input Voltage
- Solar LV Input Voltage
- Solar HV Input Current
- Solar LV Input Current
- USB QC (1) Out Power
- USB QC (2) Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- 5P8 Power I/O Port Power
- 4P8 Extra Battery Port 1 Power
- 4P8 Extra Battery Port 2 Power
- AC Output Frequency
- Max Charge SOC Setting
- Min Discharge SOC Setting
- Total Charge Energy
- Total Discharge Energy
- Status

*Switches*
- Beeper
- AC HV Output Enabled
- AC LV Output Enabled
- 12V DC Output Enabled
- 24V DC Output Enabled
- X-Boost Enabled
- AC Energy Saving Enabled
- GFCI Protection Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level

*Selects*
- Screen Timeout
- AC Timeout
- DC Timeout
- AC Output Type

</p></details>

<details><summary> DELTA_PRO_ULTRA_X <i>(sensors: 68)</i> </summary>
<p>

*Sensors*
- Battery Level
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Charge Remaining Time
- Discharge Remaining Time
- Status
- Battery 1 Level  _(disabled)_
- Battery 2 Level  _(disabled)_
- Battery 3 Level  _(disabled)_
- Battery 4 Level  _(disabled)_
- Battery 5 Level  _(disabled)_
- Battery 6 Level  _(disabled)_
- Battery 7 Level  _(disabled)_
- Battery 8 Level  _(disabled)_
- Battery 9 Level  _(disabled)_
- Battery 10 Level  _(disabled)_
- AC Input L1 Voltage  _(disabled)_
- AC Input L1 Current  _(disabled)_
- AC Input L1 Power  _(disabled)_
- AC Input L2 Voltage  _(disabled)_
- AC Input L2 Current  _(disabled)_
- AC Input L2 Power  _(disabled)_
- AC Out Power  _(disabled)_
- AC 240V Output Power  _(disabled)_
- AC 120V Output Power  _(disabled)_
- Solar (1) In Volts  _(disabled)_
- Solar (2) In Volts  _(disabled)_
- AC Output Frequency  _(disabled)_
- AC Output Power L1  _(disabled)_
- AC Output Power L2  _(disabled)_
- Max Charge Level  _(disabled)_
- Min Discharge Level  _(disabled)_
- Battery 1 Temperature  _(disabled)_
- Battery 2 Temperature  _(disabled)_
- Battery 3 Temperature  _(disabled)_
- Battery 4 Temperature  _(disabled)_
- Battery 5 Temperature  _(disabled)_
- Battery 6 Temperature  _(disabled)_
- Battery 7 Temperature  _(disabled)_
- Battery 8 Temperature  _(disabled)_
- Battery 9 Temperature  _(disabled)_
- Battery 10 Temperature  _(disabled)_
- Inverter Temperature 2  _(disabled)_
- Inverter Temperature 3  _(disabled)_
- LLC Temperature  _(disabled)_
- PCS AC Temperature  _(disabled)_
- PCS DC Temperature  _(disabled)_
- Battery Bus Voltage  _(disabled)_
- Battery Bus Current  _(disabled)_
- CMS Battery Voltage  _(disabled)_
- CMS Battery Current  _(disabled)_
- Battery State of Health  _(disabled)_
- MPPT Battery Voltage  _(disabled)_
- MPPT Battery Current  _(disabled)_
- Inverter Bus Voltage  _(disabled)_
- Charging State  _(disabled)_
- Charging State Text  _(disabled)_
- Solar 1 MPPT Pause Count  _(disabled)_
- Solar 2 MPPT Pause Count  _(disabled)_
- BMS Firmware Version  _(disabled)_
- PD Firmware Version  _(disabled)_
- LLC Firmware Version  _(disabled)_
- IoT Firmware Version  _(disabled)_
- MPPT Hardware Version  _(disabled)_
- Error Code  _(disabled)_
- BMS Error Code  _(disabled)_
- MPPT Error Code  _(disabled)_
- PD Error Code  _(disabled)_

</p></details>

<details><summary> SMART_HOME_PANEL_3 <i>(sensors: 113, binary_sensors: 4)</i> </summary>
<p>

*Sensors*
- Battery Level
- Home Load Power (energy:  _[Device Name]_ Home Load Energy)
- Grid Power (energy:  _[Device Name]_ Grid Energy)
- Storage Output Power
- Status
- Grid L1 Power  _(disabled)_
- Grid L2 Power  _(disabled)_
- Grid L1 Voltage  _(disabled)_
- Grid L2 Voltage  _(disabled)_
- Grid L1 Current  _(disabled)_
- Grid L2 Current  _(disabled)_
- Backup Reserve
- Charge Limit
- Nice to Have Threshold  _(disabled)_
- Battery Charging State
- Operating Mode
- Charge Power Limit  _(disabled)_
- Circuit 1 Power (energy:  _[Device Name]_ Circuit 1 Energy)
- Circuit 1 Voltage  _(disabled)_
- Circuit 1 Current  _(disabled)_
- Circuit 2 Power (energy:  _[Device Name]_ Circuit 2 Energy)
- Circuit 2 Voltage  _(disabled)_
- Circuit 2 Current  _(disabled)_
- Circuit 3 Power (energy:  _[Device Name]_ Circuit 3 Energy)
- Circuit 3 Voltage  _(disabled)_
- Circuit 3 Current  _(disabled)_
- Circuit 4 Power (energy:  _[Device Name]_ Circuit 4 Energy)
- Circuit 4 Voltage  _(disabled)_
- Circuit 4 Current  _(disabled)_
- Circuit 5 Power (energy:  _[Device Name]_ Circuit 5 Energy)
- Circuit 5 Voltage  _(disabled)_
- Circuit 5 Current  _(disabled)_
- Circuit 6 Power (energy:  _[Device Name]_ Circuit 6 Energy)
- Circuit 6 Voltage  _(disabled)_
- Circuit 6 Current  _(disabled)_
- Circuit 7 Power (energy:  _[Device Name]_ Circuit 7 Energy)
- Circuit 7 Voltage  _(disabled)_
- Circuit 7 Current  _(disabled)_
- Circuit 8 Power (energy:  _[Device Name]_ Circuit 8 Energy)
- Circuit 8 Voltage  _(disabled)_
- Circuit 8 Current  _(disabled)_
- Circuit 9 Power (energy:  _[Device Name]_ Circuit 9 Energy)
- Circuit 9 Voltage  _(disabled)_
- Circuit 9 Current  _(disabled)_
- Circuit 10 Power (energy:  _[Device Name]_ Circuit 10 Energy)
- Circuit 10 Voltage  _(disabled)_
- Circuit 10 Current  _(disabled)_
- Circuit 11 Power (energy:  _[Device Name]_ Circuit 11 Energy)
- Circuit 11 Voltage  _(disabled)_
- Circuit 11 Current  _(disabled)_
- Circuit 12 Power (energy:  _[Device Name]_ Circuit 12 Energy)
- Circuit 12 Voltage  _(disabled)_
- Circuit 12 Current  _(disabled)_
- Circuit 13 Power (energy:  _[Device Name]_ Circuit 13 Energy)
- Circuit 13 Voltage  _(disabled)_
- Circuit 13 Current  _(disabled)_
- Circuit 14 Power (energy:  _[Device Name]_ Circuit 14 Energy)
- Circuit 14 Voltage  _(disabled)_
- Circuit 14 Current  _(disabled)_
- Circuit 15 Power (energy:  _[Device Name]_ Circuit 15 Energy)
- Circuit 15 Voltage  _(disabled)_
- Circuit 15 Current  _(disabled)_
- Circuit 16 Power (energy:  _[Device Name]_ Circuit 16 Energy)
- Circuit 16 Voltage  _(disabled)_
- Circuit 16 Current  _(disabled)_
- Circuit 17 Power (energy:  _[Device Name]_ Circuit 17 Energy)
- Circuit 17 Voltage  _(disabled)_
- Circuit 17 Current  _(disabled)_
- Circuit 18 Power (energy:  _[Device Name]_ Circuit 18 Energy)
- Circuit 18 Voltage  _(disabled)_
- Circuit 18 Current  _(disabled)_
- Circuit 19 Power (energy:  _[Device Name]_ Circuit 19 Energy)
- Circuit 19 Voltage  _(disabled)_
- Circuit 19 Current  _(disabled)_
- Circuit 20 Power (energy:  _[Device Name]_ Circuit 20 Energy)
- Circuit 20 Voltage  _(disabled)_
- Circuit 20 Current  _(disabled)_
- Circuit 21 Power (energy:  _[Device Name]_ Circuit 21 Energy)
- Circuit 21 Voltage  _(disabled)_
- Circuit 21 Current  _(disabled)_
- Circuit 22 Power (energy:  _[Device Name]_ Circuit 22 Energy)
- Circuit 22 Voltage  _(disabled)_
- Circuit 22 Current  _(disabled)_
- Circuit 23 Power (energy:  _[Device Name]_ Circuit 23 Energy)
- Circuit 23 Voltage  _(disabled)_
- Circuit 23 Current  _(disabled)_
- Circuit 24 Power (energy:  _[Device Name]_ Circuit 24 Energy)
- Circuit 24 Voltage  _(disabled)_
- Circuit 24 Current  _(disabled)_
- Circuit 25 Power (energy:  _[Device Name]_ Circuit 25 Energy)
- Circuit 25 Voltage  _(disabled)_
- Circuit 25 Current  _(disabled)_
- Circuit 26 Power (energy:  _[Device Name]_ Circuit 26 Energy)
- Circuit 26 Voltage  _(disabled)_
- Circuit 26 Current  _(disabled)_
- Circuit 27 Power (energy:  _[Device Name]_ Circuit 27 Energy)
- Circuit 27 Voltage  _(disabled)_
- Circuit 27 Current  _(disabled)_
- Circuit 28 Power (energy:  _[Device Name]_ Circuit 28 Energy)
- Circuit 28 Voltage  _(disabled)_
- Circuit 28 Current  _(disabled)_
- Circuit 29 Power (energy:  _[Device Name]_ Circuit 29 Energy)
- Circuit 29 Voltage  _(disabled)_
- Circuit 29 Current  _(disabled)_
- Circuit 30 Power (energy:  _[Device Name]_ Circuit 30 Energy)
- Circuit 30 Voltage  _(disabled)_
- Circuit 30 Current  _(disabled)_
- Circuit 31 Power (energy:  _[Device Name]_ Circuit 31 Energy)
- Circuit 31 Voltage  _(disabled)_
- Circuit 31 Current  _(disabled)_
- Circuit 32 Power (energy:  _[Device Name]_ Circuit 32 Energy)
- Circuit 32 Voltage  _(disabled)_
- Circuit 32 Current  _(disabled)_

*Binary sensors*
- Grid
- Grid Energized
- EPS Mode  _(disabled)_
- Storm Guard  _(disabled)_

</p></details>

<details><summary> OCEAN_SMART_PANEL <i>(sensors: 143, binary_sensors: 44)</i> </summary>
<p>

*Sensors*
- Battery Level
- Home Load Power (energy:  _[Device Name]_ Home Load Energy)
- Storage Output Power
- Grid L1 Power  _(disabled)_
- Grid L2 Power  _(disabled)_
- Grid L1 Voltage  _(disabled)_
- Grid L2 Voltage  _(disabled)_
- Grid L1 Current  _(disabled)_
- Grid L2 Current  _(disabled)_
- Backup Reserve
- Charge Limit
- Nice to Have Threshold  _(disabled)_
- Battery Charging State
- Operating Mode
- Charge Power Limit  _(disabled)_
- Circuit 1 Power (energy:  _[Device Name]_ Circuit 1 Energy)
- Circuit 1 Voltage  _(disabled)_
- Circuit 1 Current  _(disabled)_
- Circuit 2 Power (energy:  _[Device Name]_ Circuit 2 Energy)
- Circuit 2 Voltage  _(disabled)_
- Circuit 2 Current  _(disabled)_
- Circuit 3 Power (energy:  _[Device Name]_ Circuit 3 Energy)
- Circuit 3 Voltage  _(disabled)_
- Circuit 3 Current  _(disabled)_
- Circuit 4 Power (energy:  _[Device Name]_ Circuit 4 Energy)
- Circuit 4 Voltage  _(disabled)_
- Circuit 4 Current  _(disabled)_
- Circuit 5 Power (energy:  _[Device Name]_ Circuit 5 Energy)
- Circuit 5 Voltage  _(disabled)_
- Circuit 5 Current  _(disabled)_
- Circuit 6 Power (energy:  _[Device Name]_ Circuit 6 Energy)
- Circuit 6 Voltage  _(disabled)_
- Circuit 6 Current  _(disabled)_
- Circuit 7 Power (energy:  _[Device Name]_ Circuit 7 Energy)
- Circuit 7 Voltage  _(disabled)_
- Circuit 7 Current  _(disabled)_
- Circuit 8 Power (energy:  _[Device Name]_ Circuit 8 Energy)
- Circuit 8 Voltage  _(disabled)_
- Circuit 8 Current  _(disabled)_
- Circuit 9 Power (energy:  _[Device Name]_ Circuit 9 Energy)
- Circuit 9 Voltage  _(disabled)_
- Circuit 9 Current  _(disabled)_
- Circuit 10 Power (energy:  _[Device Name]_ Circuit 10 Energy)
- Circuit 10 Voltage  _(disabled)_
- Circuit 10 Current  _(disabled)_
- Circuit 11 Power (energy:  _[Device Name]_ Circuit 11 Energy)
- Circuit 11 Voltage  _(disabled)_
- Circuit 11 Current  _(disabled)_
- Circuit 12 Power (energy:  _[Device Name]_ Circuit 12 Energy)
- Circuit 12 Voltage  _(disabled)_
- Circuit 12 Current  _(disabled)_
- Circuit 13 Power (energy:  _[Device Name]_ Circuit 13 Energy)
- Circuit 13 Voltage  _(disabled)_
- Circuit 13 Current  _(disabled)_
- Circuit 14 Power (energy:  _[Device Name]_ Circuit 14 Energy)
- Circuit 14 Voltage  _(disabled)_
- Circuit 14 Current  _(disabled)_
- Circuit 15 Power (energy:  _[Device Name]_ Circuit 15 Energy)
- Circuit 15 Voltage  _(disabled)_
- Circuit 15 Current  _(disabled)_
- Circuit 16 Power (energy:  _[Device Name]_ Circuit 16 Energy)
- Circuit 16 Voltage  _(disabled)_
- Circuit 16 Current  _(disabled)_
- Circuit 17 Power (energy:  _[Device Name]_ Circuit 17 Energy)
- Circuit 17 Voltage  _(disabled)_
- Circuit 17 Current  _(disabled)_
- Circuit 18 Power (energy:  _[Device Name]_ Circuit 18 Energy)
- Circuit 18 Voltage  _(disabled)_
- Circuit 18 Current  _(disabled)_
- Circuit 19 Power (energy:  _[Device Name]_ Circuit 19 Energy)
- Circuit 19 Voltage  _(disabled)_
- Circuit 19 Current  _(disabled)_
- Circuit 20 Power (energy:  _[Device Name]_ Circuit 20 Energy)
- Circuit 20 Voltage  _(disabled)_
- Circuit 20 Current  _(disabled)_
- Circuit 21 Power (energy:  _[Device Name]_ Circuit 21 Energy)
- Circuit 21 Voltage  _(disabled)_
- Circuit 21 Current  _(disabled)_
- Circuit 22 Power (energy:  _[Device Name]_ Circuit 22 Energy)
- Circuit 22 Voltage  _(disabled)_
- Circuit 22 Current  _(disabled)_
- Circuit 23 Power (energy:  _[Device Name]_ Circuit 23 Energy)
- Circuit 23 Voltage  _(disabled)_
- Circuit 23 Current  _(disabled)_
- Circuit 24 Power (energy:  _[Device Name]_ Circuit 24 Energy)
- Circuit 24 Voltage  _(disabled)_
- Circuit 24 Current  _(disabled)_
- Circuit 25 Power (energy:  _[Device Name]_ Circuit 25 Energy)
- Circuit 25 Voltage  _(disabled)_
- Circuit 25 Current  _(disabled)_
- Circuit 26 Power (energy:  _[Device Name]_ Circuit 26 Energy)
- Circuit 26 Voltage  _(disabled)_
- Circuit 26 Current  _(disabled)_
- Circuit 27 Power (energy:  _[Device Name]_ Circuit 27 Energy)
- Circuit 27 Voltage  _(disabled)_
- Circuit 27 Current  _(disabled)_
- Circuit 28 Power (energy:  _[Device Name]_ Circuit 28 Energy)
- Circuit 28 Voltage  _(disabled)_
- Circuit 28 Current  _(disabled)_
- Circuit 29 Power (energy:  _[Device Name]_ Circuit 29 Energy)
- Circuit 29 Voltage  _(disabled)_
- Circuit 29 Current  _(disabled)_
- Circuit 30 Power (energy:  _[Device Name]_ Circuit 30 Energy)
- Circuit 30 Voltage  _(disabled)_
- Circuit 30 Current  _(disabled)_
- Circuit 31 Power (energy:  _[Device Name]_ Circuit 31 Energy)
- Circuit 31 Voltage  _(disabled)_
- Circuit 31 Current  _(disabled)_
- Circuit 32 Power (energy:  _[Device Name]_ Circuit 32 Energy)
- Circuit 32 Voltage  _(disabled)_
- Circuit 32 Current  _(disabled)_
- Circuit 33 Power (energy:  _[Device Name]_ Circuit 33 Energy)
- Circuit 33 Voltage  _(disabled)_
- Circuit 33 Current  _(disabled)_
- Circuit 34 Power (energy:  _[Device Name]_ Circuit 34 Energy)
- Circuit 34 Voltage  _(disabled)_
- Circuit 34 Current  _(disabled)_
- Circuit 35 Power (energy:  _[Device Name]_ Circuit 35 Energy)
- Circuit 35 Voltage  _(disabled)_
- Circuit 35 Current  _(disabled)_
- Circuit 36 Power (energy:  _[Device Name]_ Circuit 36 Energy)
- Circuit 36 Voltage  _(disabled)_
- Circuit 36 Current  _(disabled)_
- Circuit 37 Power (energy:  _[Device Name]_ Circuit 37 Energy)
- Circuit 37 Voltage  _(disabled)_
- Circuit 37 Current  _(disabled)_
- Circuit 38 Power (energy:  _[Device Name]_ Circuit 38 Energy)
- Circuit 38 Voltage  _(disabled)_
- Circuit 38 Current  _(disabled)_
- Circuit 39 Power (energy:  _[Device Name]_ Circuit 39 Energy)
- Circuit 39 Voltage  _(disabled)_
- Circuit 39 Current  _(disabled)_
- Circuit 40 Power (energy:  _[Device Name]_ Circuit 40 Energy)
- Circuit 40 Voltage  _(disabled)_
- Circuit 40 Current  _(disabled)_
- Status
- Grid Power
- Grid Import Power (energy:  _[Device Name]_ Grid Import Energy)
- Grid Export Power (energy:  _[Device Name]_ Grid Export Energy)
- Grid L1 Reactive Power  _(disabled)_
- Grid L2 Reactive Power  _(disabled)_
- Grid L1 Apparent Power  _(disabled)_
- Grid L2 Apparent Power  _(disabled)_

*Binary sensors*
- Grid
- Grid Energized
- EPS Mode  _(disabled)_
- Storm Guard  _(disabled)_
- Circuit 1 On  _(disabled)_
- Circuit 2 On  _(disabled)_
- Circuit 3 On  _(disabled)_
- Circuit 4 On  _(disabled)_
- Circuit 5 On  _(disabled)_
- Circuit 6 On  _(disabled)_
- Circuit 7 On  _(disabled)_
- Circuit 8 On  _(disabled)_
- Circuit 9 On  _(disabled)_
- Circuit 10 On  _(disabled)_
- Circuit 11 On  _(disabled)_
- Circuit 12 On  _(disabled)_
- Circuit 13 On  _(disabled)_
- Circuit 14 On  _(disabled)_
- Circuit 15 On  _(disabled)_
- Circuit 16 On  _(disabled)_
- Circuit 17 On  _(disabled)_
- Circuit 18 On  _(disabled)_
- Circuit 19 On  _(disabled)_
- Circuit 20 On  _(disabled)_
- Circuit 21 On  _(disabled)_
- Circuit 22 On  _(disabled)_
- Circuit 23 On  _(disabled)_
- Circuit 24 On  _(disabled)_
- Circuit 25 On  _(disabled)_
- Circuit 26 On  _(disabled)_
- Circuit 27 On  _(disabled)_
- Circuit 28 On  _(disabled)_
- Circuit 29 On  _(disabled)_
- Circuit 30 On  _(disabled)_
- Circuit 31 On  _(disabled)_
- Circuit 32 On  _(disabled)_
- Circuit 33 On  _(disabled)_
- Circuit 34 On  _(disabled)_
- Circuit 35 On  _(disabled)_
- Circuit 36 On  _(disabled)_
- Circuit 37 On  _(disabled)_
- Circuit 38 On  _(disabled)_
- Circuit 39 On  _(disabled)_
- Circuit 40 On  _(disabled)_

</p></details>

<details><summary> OCEAN_PRO <i>(sensors: 247, binary_sensors: 108)</i> </summary>
<p>

*Sensors*
- Inverter Output Power
- Total Solar
- Grid Power
- Battery Pack Voltage  _(disabled)_
- Battery Packs Online  _(disabled)_
- Battery Pack Current  _(disabled)_
- Total Charge Energy
- Total Discharge Energy
- Stored Energy
- Full Energy  _(disabled)_
- Cycles
- State of Health
- Cycle State of Health  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Charge Remaining Time
- Discharge Remaining Time
- Battery Power
- PCS Phase A Voltage
- PCS Phase A Current
- PCS Phase A Power
- PCS Phase B Voltage
- PCS Phase B Current
- PCS Phase B Power
- Status
- Pack 1 Battery Level  _(disabled)_
- Pack 1 Max SoC  _(disabled)_
- Pack 1 Max Cell Volts  _(disabled)_
- Pack 1 Min Cell Volts  _(disabled)_
- Pack 1 Cell Voltage Difference  _(disabled)_
- Pack 1 Cells Balancing  _(disabled)_
- Pack 1 Cell 1 Voltage  _(disabled)_
- Pack 1 Cell 2 Voltage  _(disabled)_
- Pack 1 Cell 3 Voltage  _(disabled)_
- Pack 1 Cell 4 Voltage  _(disabled)_
- Pack 1 Cell 5 Voltage  _(disabled)_
- Pack 1 Cell 6 Voltage  _(disabled)_
- Pack 1 Cell 7 Voltage  _(disabled)_
- Pack 1 Cell 8 Voltage  _(disabled)_
- Pack 1 Cell 9 Voltage  _(disabled)_
- Pack 1 Cell 10 Voltage  _(disabled)_
- Pack 1 Cell 11 Voltage  _(disabled)_
- Pack 1 Cell 12 Voltage  _(disabled)_
- Pack 2 Battery Level  _(disabled)_
- Pack 2 Max SoC  _(disabled)_
- Pack 2 Max Cell Volts  _(disabled)_
- Pack 2 Min Cell Volts  _(disabled)_
- Pack 2 Cell Voltage Difference  _(disabled)_
- Pack 2 Cells Balancing  _(disabled)_
- Pack 2 Cell 1 Voltage  _(disabled)_
- Pack 2 Cell 2 Voltage  _(disabled)_
- Pack 2 Cell 3 Voltage  _(disabled)_
- Pack 2 Cell 4 Voltage  _(disabled)_
- Pack 2 Cell 5 Voltage  _(disabled)_
- Pack 2 Cell 6 Voltage  _(disabled)_
- Pack 2 Cell 7 Voltage  _(disabled)_
- Pack 2 Cell 8 Voltage  _(disabled)_
- Pack 2 Cell 9 Voltage  _(disabled)_
- Pack 2 Cell 10 Voltage  _(disabled)_
- Pack 2 Cell 11 Voltage  _(disabled)_
- Pack 2 Cell 12 Voltage  _(disabled)_
- Pack 3 Battery Level  _(disabled)_
- Pack 3 Max SoC  _(disabled)_
- Pack 3 Max Cell Volts  _(disabled)_
- Pack 3 Min Cell Volts  _(disabled)_
- Pack 3 Cell Voltage Difference  _(disabled)_
- Pack 3 Cells Balancing  _(disabled)_
- Pack 3 Cell 1 Voltage  _(disabled)_
- Pack 3 Cell 2 Voltage  _(disabled)_
- Pack 3 Cell 3 Voltage  _(disabled)_
- Pack 3 Cell 4 Voltage  _(disabled)_
- Pack 3 Cell 5 Voltage  _(disabled)_
- Pack 3 Cell 6 Voltage  _(disabled)_
- Pack 3 Cell 7 Voltage  _(disabled)_
- Pack 3 Cell 8 Voltage  _(disabled)_
- Pack 3 Cell 9 Voltage  _(disabled)_
- Pack 3 Cell 10 Voltage  _(disabled)_
- Pack 3 Cell 11 Voltage  _(disabled)_
- Pack 3 Cell 12 Voltage  _(disabled)_
- Pack 4 Battery Level  _(disabled)_
- Pack 4 Max SoC  _(disabled)_
- Pack 4 Max Cell Volts  _(disabled)_
- Pack 4 Min Cell Volts  _(disabled)_
- Pack 4 Cell Voltage Difference  _(disabled)_
- Pack 4 Cells Balancing  _(disabled)_
- Pack 4 Cell 1 Voltage  _(disabled)_
- Pack 4 Cell 2 Voltage  _(disabled)_
- Pack 4 Cell 3 Voltage  _(disabled)_
- Pack 4 Cell 4 Voltage  _(disabled)_
- Pack 4 Cell 5 Voltage  _(disabled)_
- Pack 4 Cell 6 Voltage  _(disabled)_
- Pack 4 Cell 7 Voltage  _(disabled)_
- Pack 4 Cell 8 Voltage  _(disabled)_
- Pack 4 Cell 9 Voltage  _(disabled)_
- Pack 4 Cell 10 Voltage  _(disabled)_
- Pack 4 Cell 11 Voltage  _(disabled)_
- Pack 4 Cell 12 Voltage  _(disabled)_
- Pack 5 Battery Level  _(disabled)_
- Pack 5 Max SoC  _(disabled)_
- Pack 5 Max Cell Volts  _(disabled)_
- Pack 5 Min Cell Volts  _(disabled)_
- Pack 5 Cell Voltage Difference  _(disabled)_
- Pack 5 Cells Balancing  _(disabled)_
- Pack 5 Cell 1 Voltage  _(disabled)_
- Pack 5 Cell 2 Voltage  _(disabled)_
- Pack 5 Cell 3 Voltage  _(disabled)_
- Pack 5 Cell 4 Voltage  _(disabled)_
- Pack 5 Cell 5 Voltage  _(disabled)_
- Pack 5 Cell 6 Voltage  _(disabled)_
- Pack 5 Cell 7 Voltage  _(disabled)_
- Pack 5 Cell 8 Voltage  _(disabled)_
- Pack 5 Cell 9 Voltage  _(disabled)_
- Pack 5 Cell 10 Voltage  _(disabled)_
- Pack 5 Cell 11 Voltage  _(disabled)_
- Pack 5 Cell 12 Voltage  _(disabled)_
- Pack 6 Battery Level  _(disabled)_
- Pack 6 Max SoC  _(disabled)_
- Pack 6 Max Cell Volts  _(disabled)_
- Pack 6 Min Cell Volts  _(disabled)_
- Pack 6 Cell Voltage Difference  _(disabled)_
- Pack 6 Cells Balancing  _(disabled)_
- Pack 6 Cell 1 Voltage  _(disabled)_
- Pack 6 Cell 2 Voltage  _(disabled)_
- Pack 6 Cell 3 Voltage  _(disabled)_
- Pack 6 Cell 4 Voltage  _(disabled)_
- Pack 6 Cell 5 Voltage  _(disabled)_
- Pack 6 Cell 6 Voltage  _(disabled)_
- Pack 6 Cell 7 Voltage  _(disabled)_
- Pack 6 Cell 8 Voltage  _(disabled)_
- Pack 6 Cell 9 Voltage  _(disabled)_
- Pack 6 Cell 10 Voltage  _(disabled)_
- Pack 6 Cell 11 Voltage  _(disabled)_
- Pack 6 Cell 12 Voltage  _(disabled)_
- Pack 7 Battery Level  _(disabled)_
- Pack 7 Max SoC  _(disabled)_
- Pack 7 Max Cell Volts  _(disabled)_
- Pack 7 Min Cell Volts  _(disabled)_
- Pack 7 Cell Voltage Difference  _(disabled)_
- Pack 7 Cells Balancing  _(disabled)_
- Pack 7 Cell 1 Voltage  _(disabled)_
- Pack 7 Cell 2 Voltage  _(disabled)_
- Pack 7 Cell 3 Voltage  _(disabled)_
- Pack 7 Cell 4 Voltage  _(disabled)_
- Pack 7 Cell 5 Voltage  _(disabled)_
- Pack 7 Cell 6 Voltage  _(disabled)_
- Pack 7 Cell 7 Voltage  _(disabled)_
- Pack 7 Cell 8 Voltage  _(disabled)_
- Pack 7 Cell 9 Voltage  _(disabled)_
- Pack 7 Cell 10 Voltage  _(disabled)_
- Pack 7 Cell 11 Voltage  _(disabled)_
- Pack 7 Cell 12 Voltage  _(disabled)_
- Pack 8 Battery Level  _(disabled)_
- Pack 8 Max SoC  _(disabled)_
- Pack 8 Max Cell Volts  _(disabled)_
- Pack 8 Min Cell Volts  _(disabled)_
- Pack 8 Cell Voltage Difference  _(disabled)_
- Pack 8 Cells Balancing  _(disabled)_
- Pack 8 Cell 1 Voltage  _(disabled)_
- Pack 8 Cell 2 Voltage  _(disabled)_
- Pack 8 Cell 3 Voltage  _(disabled)_
- Pack 8 Cell 4 Voltage  _(disabled)_
- Pack 8 Cell 5 Voltage  _(disabled)_
- Pack 8 Cell 6 Voltage  _(disabled)_
- Pack 8 Cell 7 Voltage  _(disabled)_
- Pack 8 Cell 8 Voltage  _(disabled)_
- Pack 8 Cell 9 Voltage  _(disabled)_
- Pack 8 Cell 10 Voltage  _(disabled)_
- Pack 8 Cell 11 Voltage  _(disabled)_
- Pack 8 Cell 12 Voltage  _(disabled)_
- Pack 9 Battery Level  _(disabled)_
- Pack 9 Max SoC  _(disabled)_
- Pack 9 Max Cell Volts  _(disabled)_
- Pack 9 Min Cell Volts  _(disabled)_
- Pack 9 Cell Voltage Difference  _(disabled)_
- Pack 9 Cells Balancing  _(disabled)_
- Pack 9 Cell 1 Voltage  _(disabled)_
- Pack 9 Cell 2 Voltage  _(disabled)_
- Pack 9 Cell 3 Voltage  _(disabled)_
- Pack 9 Cell 4 Voltage  _(disabled)_
- Pack 9 Cell 5 Voltage  _(disabled)_
- Pack 9 Cell 6 Voltage  _(disabled)_
- Pack 9 Cell 7 Voltage  _(disabled)_
- Pack 9 Cell 8 Voltage  _(disabled)_
- Pack 9 Cell 9 Voltage  _(disabled)_
- Pack 9 Cell 10 Voltage  _(disabled)_
- Pack 9 Cell 11 Voltage  _(disabled)_
- Pack 9 Cell 12 Voltage  _(disabled)_
- Grid Frequency
- Grid Voltage L1
- Grid Voltage L2
- Grid Current L1
- Grid Current L2
- DC Bus Voltage
- DC Bus Voltage 2
- PV1 MPPT Fault Code  _(disabled)_
- PV1 MPPT State  _(disabled)_
- PV2 MPPT Fault Code  _(disabled)_
- PV2 MPPT State  _(disabled)_
- PV3 MPPT Fault Code  _(disabled)_
- PV3 MPPT State  _(disabled)_
- PV4 MPPT Fault Code  _(disabled)_
- PV4 MPPT State  _(disabled)_
- PV5 MPPT Fault Code  _(disabled)_
- PV5 MPPT State  _(disabled)_
- PV6 MPPT Fault Code  _(disabled)_
- PV6 MPPT State  _(disabled)_
- PV7 MPPT Fault Code  _(disabled)_
- PV7 MPPT State  _(disabled)_
- PV8 MPPT Fault Code  _(disabled)_
- PV8 MPPT State  _(disabled)_
- MPPT Parallel Detect  _(disabled)_
- MPPT Bus Voltage Setpoint  _(disabled)_
- MPPT Bus Voltage  _(disabled)_
- MPPT Power Limit  _(disabled)_
- MPPT Warning  _(disabled)_
- MPPT Insulation Check Done  _(disabled)_
- Device Temperature 1  _(disabled)_
- Device Temperature 2  _(disabled)_
- Device Temperature 3  _(disabled)_
- Device Temperature 4  _(disabled)_
- Device Temperature 5  _(disabled)_
- PV1 Power (energy:  _[Device Name]_ PV1 Energy)
- PV2 Power (energy:  _[Device Name]_ PV2 Energy)
- PV3 Power (energy:  _[Device Name]_ PV3 Energy)
- PV4 Power (energy:  _[Device Name]_ PV4 Energy)
- PV5 Power (energy:  _[Device Name]_ PV5 Energy)
- PV6 Power (energy:  _[Device Name]_ PV6 Energy)
- PV7 Power (energy:  _[Device Name]_ PV7 Energy)
- PV8 Power (energy:  _[Device Name]_ PV8 Energy)
- PV1 Voltage  _(disabled)_
- PV1 Current  _(disabled)_
- PV2 Voltage  _(disabled)_
- PV2 Current  _(disabled)_
- PV3 Voltage  _(disabled)_
- PV3 Current  _(disabled)_
- PV4 Voltage  _(disabled)_
- PV4 Current  _(disabled)_
- PV5 Voltage  _(disabled)_
- PV5 Current  _(disabled)_
- PV6 Voltage  _(disabled)_
- PV6 Current  _(disabled)_
- PV7 Voltage  _(disabled)_
- PV7 Current  _(disabled)_
- PV8 Voltage  _(disabled)_
- PV8 Current  _(disabled)_

*Binary sensors*
- Pack 1 Cell 1 Balancing  _(disabled)_
- Pack 1 Cell 2 Balancing  _(disabled)_
- Pack 1 Cell 3 Balancing  _(disabled)_
- Pack 1 Cell 4 Balancing  _(disabled)_
- Pack 1 Cell 5 Balancing  _(disabled)_
- Pack 1 Cell 6 Balancing  _(disabled)_
- Pack 1 Cell 7 Balancing  _(disabled)_
- Pack 1 Cell 8 Balancing  _(disabled)_
- Pack 1 Cell 9 Balancing  _(disabled)_
- Pack 1 Cell 10 Balancing  _(disabled)_
- Pack 1 Cell 11 Balancing  _(disabled)_
- Pack 1 Cell 12 Balancing  _(disabled)_
- Pack 2 Cell 1 Balancing  _(disabled)_
- Pack 2 Cell 2 Balancing  _(disabled)_
- Pack 2 Cell 3 Balancing  _(disabled)_
- Pack 2 Cell 4 Balancing  _(disabled)_
- Pack 2 Cell 5 Balancing  _(disabled)_
- Pack 2 Cell 6 Balancing  _(disabled)_
- Pack 2 Cell 7 Balancing  _(disabled)_
- Pack 2 Cell 8 Balancing  _(disabled)_
- Pack 2 Cell 9 Balancing  _(disabled)_
- Pack 2 Cell 10 Balancing  _(disabled)_
- Pack 2 Cell 11 Balancing  _(disabled)_
- Pack 2 Cell 12 Balancing  _(disabled)_
- Pack 3 Cell 1 Balancing  _(disabled)_
- Pack 3 Cell 2 Balancing  _(disabled)_
- Pack 3 Cell 3 Balancing  _(disabled)_
- Pack 3 Cell 4 Balancing  _(disabled)_
- Pack 3 Cell 5 Balancing  _(disabled)_
- Pack 3 Cell 6 Balancing  _(disabled)_
- Pack 3 Cell 7 Balancing  _(disabled)_
- Pack 3 Cell 8 Balancing  _(disabled)_
- Pack 3 Cell 9 Balancing  _(disabled)_
- Pack 3 Cell 10 Balancing  _(disabled)_
- Pack 3 Cell 11 Balancing  _(disabled)_
- Pack 3 Cell 12 Balancing  _(disabled)_
- Pack 4 Cell 1 Balancing  _(disabled)_
- Pack 4 Cell 2 Balancing  _(disabled)_
- Pack 4 Cell 3 Balancing  _(disabled)_
- Pack 4 Cell 4 Balancing  _(disabled)_
- Pack 4 Cell 5 Balancing  _(disabled)_
- Pack 4 Cell 6 Balancing  _(disabled)_
- Pack 4 Cell 7 Balancing  _(disabled)_
- Pack 4 Cell 8 Balancing  _(disabled)_
- Pack 4 Cell 9 Balancing  _(disabled)_
- Pack 4 Cell 10 Balancing  _(disabled)_
- Pack 4 Cell 11 Balancing  _(disabled)_
- Pack 4 Cell 12 Balancing  _(disabled)_
- Pack 5 Cell 1 Balancing  _(disabled)_
- Pack 5 Cell 2 Balancing  _(disabled)_
- Pack 5 Cell 3 Balancing  _(disabled)_
- Pack 5 Cell 4 Balancing  _(disabled)_
- Pack 5 Cell 5 Balancing  _(disabled)_
- Pack 5 Cell 6 Balancing  _(disabled)_
- Pack 5 Cell 7 Balancing  _(disabled)_
- Pack 5 Cell 8 Balancing  _(disabled)_
- Pack 5 Cell 9 Balancing  _(disabled)_
- Pack 5 Cell 10 Balancing  _(disabled)_
- Pack 5 Cell 11 Balancing  _(disabled)_
- Pack 5 Cell 12 Balancing  _(disabled)_
- Pack 6 Cell 1 Balancing  _(disabled)_
- Pack 6 Cell 2 Balancing  _(disabled)_
- Pack 6 Cell 3 Balancing  _(disabled)_
- Pack 6 Cell 4 Balancing  _(disabled)_
- Pack 6 Cell 5 Balancing  _(disabled)_
- Pack 6 Cell 6 Balancing  _(disabled)_
- Pack 6 Cell 7 Balancing  _(disabled)_
- Pack 6 Cell 8 Balancing  _(disabled)_
- Pack 6 Cell 9 Balancing  _(disabled)_
- Pack 6 Cell 10 Balancing  _(disabled)_
- Pack 6 Cell 11 Balancing  _(disabled)_
- Pack 6 Cell 12 Balancing  _(disabled)_
- Pack 7 Cell 1 Balancing  _(disabled)_
- Pack 7 Cell 2 Balancing  _(disabled)_
- Pack 7 Cell 3 Balancing  _(disabled)_
- Pack 7 Cell 4 Balancing  _(disabled)_
- Pack 7 Cell 5 Balancing  _(disabled)_
- Pack 7 Cell 6 Balancing  _(disabled)_
- Pack 7 Cell 7 Balancing  _(disabled)_
- Pack 7 Cell 8 Balancing  _(disabled)_
- Pack 7 Cell 9 Balancing  _(disabled)_
- Pack 7 Cell 10 Balancing  _(disabled)_
- Pack 7 Cell 11 Balancing  _(disabled)_
- Pack 7 Cell 12 Balancing  _(disabled)_
- Pack 8 Cell 1 Balancing  _(disabled)_
- Pack 8 Cell 2 Balancing  _(disabled)_
- Pack 8 Cell 3 Balancing  _(disabled)_
- Pack 8 Cell 4 Balancing  _(disabled)_
- Pack 8 Cell 5 Balancing  _(disabled)_
- Pack 8 Cell 6 Balancing  _(disabled)_
- Pack 8 Cell 7 Balancing  _(disabled)_
- Pack 8 Cell 8 Balancing  _(disabled)_
- Pack 8 Cell 9 Balancing  _(disabled)_
- Pack 8 Cell 10 Balancing  _(disabled)_
- Pack 8 Cell 11 Balancing  _(disabled)_
- Pack 8 Cell 12 Balancing  _(disabled)_
- Pack 9 Cell 1 Balancing  _(disabled)_
- Pack 9 Cell 2 Balancing  _(disabled)_
- Pack 9 Cell 3 Balancing  _(disabled)_
- Pack 9 Cell 4 Balancing  _(disabled)_
- Pack 9 Cell 5 Balancing  _(disabled)_
- Pack 9 Cell 6 Balancing  _(disabled)_
- Pack 9 Cell 7 Balancing  _(disabled)_
- Pack 9 Cell 8 Balancing  _(disabled)_
- Pack 9 Cell 9 Balancing  _(disabled)_
- Pack 9 Cell 10 Balancing  _(disabled)_
- Pack 9 Cell 11 Balancing  _(disabled)_
- Pack 9 Cell 12 Balancing  _(disabled)_

</p></details>

<details><summary> RIVER_MAX <i>(sensors: 49, switches: 5, sliders: 1, selects: 3)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- Battery Level
- Total In Power
- Total Out Power
- Solar In Current
- Solar In Voltage
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- DC Out Power
- Type-C Out Power
- DC Temperature  _(disabled)_
- USB C Temperature  _(disabled)_
- USB (1) Out Power
- USB (2) Out Power
- USB (3) Out Power
- Remaining Time
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Current  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Inverter Inside Temperature
- Inverter Outside Temperature
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Slave Battery Level  _(auto)_
- Slave Design Capacity  _(disabled)_
- Slave Full Capacity  _(disabled)_
- Slave Remain Capacity  _(disabled)_
- Slave Battery Temperature  _(auto)_
- Slave Min Cell Temperature  _(disabled)_
- Slave Max Cell Temperature  _(disabled)_
- Slave Battery Current  _(disabled)_
- Slave Battery Volts  _(disabled)_
- Slave Min Cell Volts  _(disabled)_
- Slave Max Cell Volts  _(disabled)_
- Slave Cycles  _(auto)_
- Status

*Switches*
- Beeper
- AC Enabled
- DC (12V) Enabled
- X-Boost Enabled
- Auto Fan Speed

*Sliders (numbers)*
- Max Charge Level

*Selects*
- Unit Timeout
- DC (12V) Timeout
- AC Timeout

</p></details>

<details><summary> RIVER_PRO <i>(sensors: 47, switches: 7, sliders: 1, selects: 3)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- Battery Level
- Total In Power
- Total Out Power
- Solar In Current
- Solar In Voltage
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- DC Out Power
- Type-C Out Power
- DC Temperature  _(disabled)_
- USB C Temperature  _(disabled)_
- USB (1) Out Power
- USB (2) Out Power
- USB (3) Out Power
- Remaining Time
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Current  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Inverter Inside Temperature
- Inverter Outside Temperature
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Slave Battery Level  _(auto)_
- Slave Full Capacity  _(disabled)_
- Slave Remain Capacity  _(disabled)_
- Slave Cycles  _(auto)_
- Slave Battery Temperature  _(auto)_
- Slave Min Cell Temperature  _(disabled)_
- Slave Max Cell Temperature  _(disabled)_
- Slave Battery Current  _(disabled)_
- Slave Battery Volts  _(disabled)_
- Slave Min Cell Volts  _(disabled)_
- Slave Max Cell Volts  _(disabled)_
- Status

*Switches*
- Beeper
- AC Always On
- DC (12V) Enabled
- AC Enabled
- X-Boost Enabled
- AC Slow Charging
- Auto Fan Speed

*Sliders (numbers)*
- Max Charge Level

*Selects*
- Unit Timeout
- DC (12V) Timeout
- AC Timeout

</p></details>

<details><summary> RIVER_MINI <i>(sensors: 17, switches: 2, sliders: 1)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar In Voltage
- Solar In Current
- Inverter Inside Temperature
- Inverter Outside Temperature
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Total In Power
- Total Out Power
- Cycles

*Switches*
- AC Enabled
- X-Boost Enabled

*Sliders (numbers)*
- Max Charge Level

</p></details>

<details><summary> DELTA_MINI <i>(sensors: 39, switches: 4, sliders: 3, selects: 4)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Battery Level (Precise)  _(disabled)_
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Level (Precise)  _(disabled)_
- Total In Power
- Total Out Power
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar In Power
- Solar In Voltage
- Solar In Current
- DC Out Power
- DC Out Voltage
- DC Car Out Power
- DC Anderson Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Cycles
- Battery Temperature  _(disabled)_
- Main Battery Current  _(disabled)_
- Battery Volts  _(disabled)_
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Status

*Switches*
- Beeper
- DC (12V) Enabled
- AC Enabled
- X-Boost Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power

*Selects*
- DC (12V) Charge Current
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> DELTA_MAX <i>(sensors: 70, switches: 7, sliders: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Battery Level (Precise)  _(disabled)_
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Level (Precise)  _(disabled)_
- Total In Power
- Total Out Power
- Main Battery Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar In Power
- Solar In Voltage
- Solar In Current
- DC Out Power
- DC Out Voltage
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Slave 1 Battery Level  _(auto)_
- Slave 1 Battery Level (Precise)  _(disabled)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 State of Health
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_
- Slave 2 Battery Level  _(auto)_
- Slave 2 Battery Level (Precise)  _(disabled)_
- Slave 2 Design Capacity  _(disabled)_
- Slave 2 Full Capacity  _(disabled)_
- Slave 2 Remain Capacity  _(disabled)_
- Slave 2 State of Health
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Battery Current  _(disabled)_
- Slave 2 Battery Volts  _(disabled)_
- Slave 2 Min Cell Volts  _(disabled)_
- Slave 2 Max Cell Volts  _(disabled)_
- Slave 2 Battery Current  _(disabled)_
- Slave 2 Battery Temperature  _(auto)_
- Slave 2 In Power  _(auto)_
- Slave 2 Out Power  _(auto)_
- Slave 1 Cycles  _(disabled)_
- Slave 2 Cycles  _(disabled)_
- Status

*Switches*
- Beeper
- USB Enabled
- AC Always On
- Prio Solar Charging
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

</p></details>

<details><summary> DELTA_2_MAX <i>(sensors: 80, switches: 7, sliders: 6, selects: 3)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Total In Power
- Total Out Power
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar (1) In Power
- Solar (2) In Power
- Solar (1) In Volts
- Solar (2) In Volts
- Solar (1) In Amps
- Solar (2) In Amps
- DC Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Battery level SOC  _(auto)_
- Slave 1 Cumulative Capacity Charge (mAh)  _(auto)_
- Slave 1 Cumulative Energy Charge (Wh)  _(disabled)_
- Slave 1 Cumulative Capacity Discharge (mAh)  _(auto)_
- Slave 1 Cumulative Energy Discharge (Wh)  _(disabled)_
- Slave 1 Battery Level  _(auto)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 Min Cell Temperature  _(disabled)_
- Slave 1 Max Cell Temperature  _(disabled)_
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Cycles  _(auto)_
- Slave 1 State of Health  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_
- Slave 1 Battery level SOC  _(auto)_
- Slave 2 Cumulative Capacity Charge (mAh)  _(disabled)_
- Slave 2 Cumulative Energy Charge (Wh)  _(auto)_
- Slave 2 Cumulative Capacity Discharge (mAh)  _(disabled)_
- Slave 2 Cumulative Energy Discharge (Wh)  _(auto)_
- Slave 2 Battery Level  _(auto)_
- Slave 2 Design Capacity  _(disabled)_
- Slave 2 Full Capacity  _(disabled)_
- Slave 2 Remain Capacity  _(disabled)_
- Slave 2 Battery Temperature  _(auto)_
- Slave 2 Min Cell Temperature  _(disabled)_
- Slave 2 Max Cell Temperature  _(disabled)_
- Slave 2 Battery Volts  _(disabled)_
- Slave 2 Min Cell Volts  _(disabled)_
- Slave 2 Max Cell Volts  _(disabled)_
- Slave 2 Cycles  _(auto)_
- Slave 2 State of Health  _(auto)_
- Slave 2 In Power  _(auto)_
- Slave 2 Out Power  _(auto)_
- Slave 2 Battery level SOC  _(auto)_
- Status
- Status (Scheduled)

*Switches*
- Beeper
- USB Enabled
- AC Always On
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

*Selects*
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> POWERSTREAM <i>(sensors: 63, switches: 1, sliders: 3, selects: 1)</i> </summary>
<p>

*Sensors*
- ESP Temperature
- Solar 1 Watts
- Solar 1 Input Potential
- Solar 1 Op Potential
- Solar 1 Current
- Solar 1 Temperature
- Solar 1 Relay Status
- Solar 1 Error Code  _(disabled)_
- Solar 1 Warning Code  _(disabled)_
- Solar 1 Status  _(disabled)_
- Solar 2 Watts
- Solar 2 Input Potential
- Solar 2 Op Potential
- Solar 2 Current
- Solar 2 Temperature
- Solar 2 Relay Status
- Solar 2 Error Code  _(disabled)_
- Solar 2 Warning Code  _(disabled)_
- Solar 2 Status  _(disabled)_
- Battery Type  _(disabled)_
- Battery Charge
- Battery Input Watts
- Battery Input Potential
- Battery Op Potential
- Battery Input Current
- Battery Temperature
- Charge Time
- Discharge Time
- Battery Error Code  _(disabled)_
- Battery Warning Code  _(disabled)_
- Battery Status  _(disabled)_
- LLC Input Potential  _(disabled)_
- LLC Op Potential  _(disabled)_
- LLC Temperature
- LLC Error Code  _(disabled)_
- LLC Warning Code  _(disabled)_
- LLC Status  _(disabled)_
- Inverter On/Off Status
- Inverter Output Watts
- Inverter Output Potential  _(disabled)_
- Inverter Op Potential
- Inverter Output Current
- Inverter Frequency
- Inverter Temperature
- Inverter Relay Status
- Inverter Error Code  _(disabled)_
- Inverter Warning Code  _(disabled)_
- Inverter Status  _(disabled)_
- Custom Load Power
- Smart Plug Loads
- Rated Power
- Lower Battery Limit  _(disabled)_
- Upper Battery Limit  _(disabled)_
- Wireless Error Code  _(disabled)_
- Wireless Warning Code  _(disabled)_
- LED Brightness  _(disabled)_
- Heartbeat Frequency  _(disabled)_
- PV1 Today Energy Total
- PV2 Today Energy Total
- From Battery Today Energy Total
- To Battery Today Energy Total
- To Smart Plugs Today Energy Total
- Status

*Switches*
- Feed-in Control

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Custom Load Power

*Selects*
- Power supply mode

</p></details>

<details><summary> GLACIER <i>(sensors: 29, binary_sensors: 4, switches: 3, sliders: 3)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- Battery Level
- Battery Charging State
- Total In Power
- Total Out Power
- Motor Power
- Charge Remaining Time
- Discharge Remaining Time
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- XT60 State
- Fan Level
- Ambient Temperature
- Exhaust Temperature
- Water Temperature
- Left Temperature
- Right Temperature
- Ice Time Remain
- Ice Percentage
- Ice Make Mode
- Status

*Binary sensors*
- Battery Present
- Dual Zone Mode
- Ice Alert
- Ice Water Level OK

*Switches*
- Beeper
- Eco Mode
- Power

*Sliders (numbers)*
- Left Set Temperature
- Combined Set Temperature
- Right Set Temperature

</p></details>

<details><summary> GLACIER_CLASSIC <i>(sensors: 50, binary_sensors: 3, switches: 5, sliders: 4, selects: 2)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- Battery Level
- Battery Charging State
- Total In Power
- Total Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Battery Remaining Time  _(disabled)_
- Cycles
- Battery Temperature
- Min MOS Temperature  _(disabled)_
- Max MOS Temperature  _(disabled)_
- Left Temperature  _(disabled)_
- Right Temperature  _(disabled)_
- Combined Temperature  _(disabled)_
- Battery Pack Temperature  _(disabled)_
- Input Voltage  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Battery Current  _(disabled)_
- Target Charge Current  _(disabled)_
- Actual Battery SOC  _(disabled)_
- Battery SOC Delta  _(disabled)_
- Target Battery SOC  _(disabled)_
- Screen Off Time
- Device Standby Time  _(disabled)_
- Runtime Full Upload Period  _(disabled)_
- Runtime Incremental Upload Period  _(disabled)_
- Display Full Upload Period  _(disabled)_
- Display Incremental Upload Period  _(disabled)_
- BMS Fault Code  _(disabled)_
- BMS Error Code  _(disabled)_
- PD Error Code  _(disabled)_
- All Error Code  _(disabled)_
- All BMS Fault  _(disabled)_
- BQ System Status Register  _(disabled)_
- BMS Serial  _(disabled)_
- Main BMS Serial  _(disabled)_
- BMS Hardware Version  _(disabled)_
- BMS Warning State  _(disabled)_
- Open BMS Index  _(disabled)_
- Max Available Modules  _(disabled)_
- Temperature Unit  _(disabled)_
- Temperature Unit Raw  _(disabled)_
- Status
- Protobuf Debug  _(disabled)_

*Binary sensors*
- Dual Zone Mode
- Lid Status
- External Supply Connected

*Switches*
- Beeper
- Eco Mode
- Child Lock
- Simple Mode
- Temperature Alert

*Sliders (numbers)*
- Left Set Temperature
- Right Set Temperature
- Max Charge Level
- Min Discharge Level

*Selects*
- Battery Protection
- Device Standby Time

</p></details>

<details><summary> WAVE_2 <i>(sensors: 27, sliders: 1, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Remain Capacity  _(disabled)_
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Charge Remaining Time
- Discharge Remaining Time
- Condensation temperature  _(disabled)_
- Return air temperature in condensation zone  _(disabled)_
- Air outlet temperature  _(disabled)_
- Evaporation temperature  _(disabled)_
- Exhaust temperature  _(disabled)_
- Evaporation zone return air temperature  _(disabled)_
- Air outlet temperature  _(disabled)_
- Ambient temperature  _(disabled)_
- PV input power
- Battery output power
- PV charging power
- AC input power
- Power supply power
- System power
- Battery power
- Motor operating power
- Battery output power
- AC input power
- PV input power
- Status

*Sliders (numbers)*
- Set Temperature

*Selects*
- Wind speed
- Main mode
- Remote startup/shutdown
- Sub-mode
- Temperature unit

</p></details>

<details><summary> WAVE_3 <i>(sensors: 18, switches: 2, sliders: 1, selects: 3)</i> </summary>
<p>

*Sensors*
- Total In Power
- Total Out Power
- AC Out Power
- AC In Power
- DC Battery Power
- Solar In Power
- Self Consumption Power  _(disabled)_
- Main Battery Level
- Water Level
- Discharge Remaining Time
- Charge Remaining Time
- Power Off Delay Remaining
- Ambient Temperature
- Indoor Supply Air Temp  _(disabled)_
- Condenser Temp  _(disabled)_
- Evaporator Temp  _(disabled)_
- BMS Error Code  _(disabled)_
- Status

*Switches*
- Beeper
- Auto Drain

*Sliders (numbers)*
- Screen Brightness

*Selects*
- Screen Timeout
- Unit Timeout
- Auto-Off Timeout

</p></details>

<details><summary> SMART_METER <i>(sensors: 18)</i> </summary>
<p>

*Sensors*
- Power Grid Global
- Power Grid L1  _(disabled)_
- Power Grid L2  _(disabled)_
- Power Grid L3  _(disabled)_
- Power Grid (L1) In Amps  _(disabled)_
- Power Grid (L2) In Amps  _(disabled)_
- Power Grid (L3) In Amps  _(disabled)_
- Power Grid (L1) Volts  _(disabled)_
- Power Grid (L2) Volts  _(disabled)_
- Power Grid (L3) Volts  _(disabled)_
- L1 net energy daily  _(disabled)_
- L2 net energy daily  _(disabled)_
- L3 net energy daily  _(disabled)_
- Net energy consumption
- Lifetime delivery
- Lifetime consumption
- Timezone  _(disabled)_
- Status

</p></details>

<details><summary> SMART_PLUG <i>(sensors: 5, switches: 1, sliders: 2)</i> </summary>
<p>

*Sensors*
- Temperature
- Volts
- Current
- Power
- Status

*Switches*
- On

*Sliders (numbers)*
- Brightness
- Max Power

</p></details>

<details><summary> SMART_GENERATOR <i>(sensors: 19, binary_sensors: 1, switches: 2)</i> </summary>
<p>

*Sensors*
- AC Out Power
- DC Out Power
- Total Out Power
- Generator Max Output Power
- Fuel Level
- Remaining Time
- Motor Run Time
- AC Out Volts
- DC Out Voltage
- AC Out Current
- DC Out Current
- Temperature
- System Mode
- Error Code
- Generator Type  _(disabled)_
- Unit Number  _(disabled)_
- Firmware Version  _(disabled)_
- Cell ID  _(disabled)_
- Status

*Binary sensors*
- DC Output State

*Switches*
- Generator Motor
- AC Enabled

</p></details>

<details><summary> STREAM_AC <i>(sensors: 42)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)  _(disabled)_
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)  _(disabled)_
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time
- Stored Energy  _(auto)_
- Max Charge Level
- Min Discharge Level
- Cycles  _(disabled)_
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power  _(disabled)_
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time  _(disabled)_
- Battery Level
- State of Health  _(disabled)_
- Power AC SYS  _(disabled)_
- Battery Temperature  _(disabled)_
- Battery Volts  _(disabled)_

</p></details>

<details><summary> STREAM_AC_5000 <i>(sensors: 30, binary_sensors: 1, switches: 3, sliders: 4, selects: 1)</i> </summary>
<p>

*Sensors*
- Battery Level
- Power Battery SOC  _(disabled)_
- Battery Level (BMS)  _(disabled)_
- Battery Level (pack)  _(disabled)_
- Stored Energy
- Remaining Time
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time  _(disabled)_
- Grid Port Power
- Battery Power
- Charge Power Limit  _(disabled)_
- Max Discharge Power  _(disabled)_
- Feed-in Power Max  _(disabled)_
- Power Grid Global
- Power Grid L1
- Power Grid L2
- Power Grid L3
- Power Grid (L1) Volts  _(disabled)_
- Power Grid (L2) Volts  _(disabled)_
- Power Grid (L3) Volts  _(disabled)_
- Power Grid Frequency  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Real State of Health  _(disabled)_
- State of Health  _(disabled)_
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)
- Cumulative Energy Discharge (Wh)
- Status

*Binary sensors*
- P1 Meter Link

*Switches*
- AC Output
- X-Boost
- UPS Mode

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Net Power Out Limit
- Net Power In Limit

*Selects*
- Work Mode

</p></details>

<details><summary> STREAM_PRO <i>(sensors: 42)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)  _(disabled)_
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)  _(disabled)_
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time
- Stored Energy  _(auto)_
- Max Charge Level
- Min Discharge Level
- Cycles  _(disabled)_
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power  _(disabled)_
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time  _(disabled)_
- Battery Level
- State of Health  _(disabled)_
- Power AC SYS  _(disabled)_
- Battery Temperature  _(disabled)_
- Battery Volts  _(disabled)_

</p></details>

<details><summary> STREAM_ULTRA <i>(sensors: 42)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)  _(disabled)_
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)  _(disabled)_
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time
- Stored Energy  _(auto)_
- Max Charge Level
- Min Discharge Level
- Cycles  _(disabled)_
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power  _(disabled)_
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time  _(disabled)_
- Battery Level
- State of Health  _(disabled)_
- Power AC SYS  _(disabled)_
- Battery Temperature  _(disabled)_
- Battery Volts  _(disabled)_

</p></details>

<details><summary> STREAM_ULTRA_X <i>(sensors: 42)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)  _(disabled)_
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)  _(disabled)_
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time
- Stored Energy  _(auto)_
- Max Charge Level
- Min Discharge Level
- Cycles  _(disabled)_
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power  _(disabled)_
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time  _(disabled)_
- Battery Level
- State of Health  _(disabled)_
- Power AC SYS  _(disabled)_
- Battery Temperature  _(disabled)_
- Battery Volts  _(disabled)_

</p></details>

<details><summary> STREAM_MICROINVERTER <i>(sensors: 17)</i> </summary>
<p>

*Sensors*
- Power AC
- Power Volts  _(disabled)_
- Power In Amps  _(disabled)_
- Grid Frequency
- Grid Connection Status
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV1 Volts  _(auto)_
- Power PV2 Volts  _(auto)_
- Power PV1 In Amps  _(auto)_
- Power PV2 In Amps  _(auto)_
- WiFi Signal Strength
- Feed-in Power Limit
- Feed-in Power Max
- Status (Scheduled)

</p></details>

### Devices available with public_api
<details><summary> DELTA Max (API) <i>(sensors: 70, switches: 7, sliders: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Battery Level (Precise)  _(disabled)_
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Level (Precise)  _(disabled)_
- Total In Power
- Total Out Power
- Main Battery Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar In Power
- Solar In Voltage
- Solar In Current
- DC Out Power
- DC Out Voltage
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Slave 1 Battery Level  _(auto)_
- Slave 1 Battery Level (Precise)  _(disabled)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 State of Health
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_
- Slave 2 Battery Level  _(auto)_
- Slave 2 Battery Level (Precise)  _(disabled)_
- Slave 2 Design Capacity  _(disabled)_
- Slave 2 Full Capacity  _(disabled)_
- Slave 2 Remain Capacity  _(disabled)_
- Slave 2 State of Health
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Battery Current  _(disabled)_
- Slave 2 Battery Volts  _(disabled)_
- Slave 2 Min Cell Volts  _(disabled)_
- Slave 2 Max Cell Volts  _(disabled)_
- Slave 2 Battery Current  _(disabled)_
- Slave 2 Battery Temperature  _(auto)_
- Slave 2 In Power  _(auto)_
- Slave 2 Out Power  _(auto)_
- Slave 1 Cycles  _(disabled)_
- Slave 2 Cycles  _(disabled)_
- Status

*Switches*
- Beeper
- USB Enabled
- AC Always On
- Prio Solar Charging
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

</p></details>

<details><summary> DELTA Pro (API) <i>(sensors: 71, switches: 6, sliders: 6, selects: 4)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Battery Level (Precise)  _(disabled)_
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Level (Precise)  _(disabled)_
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Main Battery Current
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar In Power
- Solar In Voltage
- Solar In Current
- DC Out Power
- DC Out Voltage
- DC Car Out Power
- DC Anderson Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Solar In Energy
- Battery Charge Energy from AC
- Battery Charge Energy from DC
- Battery Discharge Energy to AC
- Battery Discharge Energy to DC
- Slave 1 Battery Level  _(auto)_
- Slave 1 Battery Level (Precise)  _(disabled)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 State of Health
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_
- Slave 2 Battery Level  _(auto)_
- Slave 2 Battery Level (Precise)  _(disabled)_
- Slave 2 Design Capacity  _(disabled)_
- Slave 2 Full Capacity  _(disabled)_
- Slave 2 Remain Capacity  _(disabled)_
- Slave 2 State of Health
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Battery Current  _(disabled)_
- Slave 2 Battery Volts  _(disabled)_
- Slave 2 Min Cell Volts  _(disabled)_
- Slave 2 Max Cell Volts  _(disabled)_
- Slave 2 Battery Current  _(disabled)_
- Slave 2 Battery Temperature  _(auto)_
- Slave 2 In Power  _(auto)_
- Slave 2 Out Power  _(auto)_
- Slave 1 Cycles  _(disabled)_
- Slave 2 Cycles  _(disabled)_
- Status

*Switches*
- Beeper
- DC (12V) Enabled
- AC Enabled
- X-Boost Enabled
- AC Always On
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

*Selects*
- DC (12V) Charge Current
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> DELTA Pro Ultra (API) <i>(sensors: 58, switches: 3, sliders: 4)</i> </summary>
<p>

*Sensors*
- Status (Scheduled)
- Remaining Time
- Battery level SOC
- Battery Count
- Wireless 4G Data Max  _(disabled)_
- Wireless 4G Data Remaining  _(disabled)_
- Wireless 4G Resgistered  _(disabled)_
- Wireless 4G Error Code  _(disabled)_
- Wireless 4G SIM ID  _(disabled)_
- Internet Connection Type  _(disabled)_
- Error Code
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- Power I/O Port Input Power (energy:  _[Device Name]_ Power I/O Port Input Energy)
- Power I/O Port Input Current  _(disabled)_
- Power I/O Port Input Voltage  _(disabled)_
- Power I/O Port Output Power (energy:  _[Device Name]_ Power I/O Port Output Energy)
- Power I/O Port Output Current  _(disabled)_
- Power I/O Port Output Voltage  _(disabled)_
- Power I/O Port Input Type
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC In Current  _(disabled)_
- AC In Volts  _(disabled)_
- USB (1) Out Power (energy:  _[Device Name]_ USB (1) Out Energy)
- USB (2) Out Power (energy:  _[Device Name]_ USB (2) Out Energy)
- Type-C (1) Out Power (energy:  _[Device Name]_ Type-C (1) Out Energy)
- Type-C (2) Out Power (energy:  _[Device Name]_ Type-C (2) Out Energy)
- Solar (1) In Power (energy:  _[Device Name]_ Solar (1) In Energy)
- Solar (1) In Amps  _(disabled)_
- Solar (1) In Volts  _(disabled)_
- Solar (2) In Power (energy:  _[Device Name]_ Solar (2) In Energy)
- Solar (2) In Amps  _(disabled)_
- Solar (2) In Volts  _(disabled)_
- AC (1) Out Power (energy:  _[Device Name]_ AC (1) Out Energy)
- AC (1) Out Current  _(disabled)_
- AC (1) Out Voltage  _(disabled)_
- AC (1) Out Frequency  _(disabled)_
- AC (2) Out Power (energy:  _[Device Name]_ AC (2) Out Energy)
- AC (2) Out Current  _(disabled)_
- AC (2) Out Voltage  _(disabled)_
- AC (2) Out Frequency  _(disabled)_
- AC (3) Out Power (energy:  _[Device Name]_ AC (3) Out Energy)
- AC (3) Out Current  _(disabled)_
- AC (3) Out Voltage  _(disabled)_
- AC (3) Out Frequency  _(disabled)_
- AC (4) Out Power (energy:  _[Device Name]_ AC (4) Out Energy)
- AC (4) Out Current  _(disabled)_
- AC (4) Out Voltage  _(disabled)_
- AC (4) Out Frequency  _(disabled)_
- AC (5) Out Power (energy:  _[Device Name]_ AC (5) Out Energy)
- AC (5) Out Current  _(disabled)_
- AC (5) Out Voltage  _(disabled)_
- AC (5) Out Frequency  _(disabled)_
- AC (6) Out Power (energy:  _[Device Name]_ AC (6) Out Energy)
- AC (6) Out Current  _(disabled)_
- AC (6) Out Voltage  _(disabled)_
- AC (6) Out Frequency  _(disabled)_
- DC Anderson Out Power (energy:  _[Device Name]_ DC Anderson Out Energy)

*Switches*
- Wireless 4G Enabled
- Battery Auto-Heating Enabled
- DC Mode

*Sliders (numbers)*
- Min Discharge Level
- Max Charge Level
- AC Charging Power
- Power I/O Port Charging Power

</p></details>

<details><summary> DELTA 2 (API) <i>(sensors: 47, switches: 8, sliders: 6, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- AC In Volts
- AC Out Volts
- Solar In Power (energy:  _[Device Name]_ Solar In Energy)
- DC Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Slave Battery Level  _(auto)_
- Slave Design Capacity  _(disabled)_
- Slave Full Capacity  _(disabled)_
- Slave Remain Capacity  _(disabled)_
- Slave State of Health
- Slave Battery Temperature  _(auto)_
- Slave Min Cell Temperature  _(disabled)_
- Slave Max Cell Temperature  _(disabled)_
- Slave Battery Volts  _(disabled)_
- Slave Min Cell Volts  _(disabled)_
- Slave Max Cell Volts  _(disabled)_
- Slave Cycles  _(auto)_
- Slave In Power  _(auto)_
- Slave Out Power  _(auto)_
- Status

*Switches*
- Beeper
- USB Enabled
- AC Always On
- Prio Solar Charging
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

*Selects*
- DC (12V) Charge Current
- Screen Timeout
- Unit Timeout
- AC Timeout
- DC (12V) Timeout

</p></details>

<details><summary> DELTA 2 Max (API) <i>(sensors: 80, switches: 7, sliders: 6, selects: 3)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Total In Power
- Total Out Power
- AC In Power
- AC Out Power
- AC In Volts
- AC Out Volts
- Solar (1) In Power
- Solar (2) In Power
- Solar (1) In Volts
- Solar (2) In Volts
- Solar (1) In Amps
- Solar (2) In Amps
- DC Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- USB (1) Out Power
- USB (2) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Battery level SOC  _(auto)_
- Slave 1 Cumulative Capacity Charge (mAh)  _(auto)_
- Slave 1 Cumulative Energy Charge (Wh)  _(disabled)_
- Slave 1 Cumulative Capacity Discharge (mAh)  _(auto)_
- Slave 1 Cumulative Energy Discharge (Wh)  _(disabled)_
- Slave 1 Battery Level  _(auto)_
- Slave 1 Design Capacity  _(disabled)_
- Slave 1 Full Capacity  _(disabled)_
- Slave 1 Remain Capacity  _(disabled)_
- Slave 1 Battery Temperature  _(auto)_
- Slave 1 Min Cell Temperature  _(disabled)_
- Slave 1 Max Cell Temperature  _(disabled)_
- Slave 1 Battery Volts  _(disabled)_
- Slave 1 Min Cell Volts  _(disabled)_
- Slave 1 Max Cell Volts  _(disabled)_
- Slave 1 Cycles  _(auto)_
- Slave 1 State of Health  _(auto)_
- Slave 1 In Power  _(auto)_
- Slave 1 Out Power  _(auto)_
- Slave 1 Battery level SOC  _(auto)_
- Slave 2 Cumulative Capacity Charge (mAh)  _(disabled)_
- Slave 2 Cumulative Energy Charge (Wh)  _(auto)_
- Slave 2 Cumulative Capacity Discharge (mAh)  _(disabled)_
- Slave 2 Cumulative Energy Discharge (Wh)  _(auto)_
- Slave 2 Battery Level  _(auto)_
- Slave 2 Design Capacity  _(disabled)_
- Slave 2 Full Capacity  _(disabled)_
- Slave 2 Remain Capacity  _(disabled)_
- Slave 2 Battery Temperature  _(auto)_
- Slave 2 Min Cell Temperature  _(disabled)_
- Slave 2 Max Cell Temperature  _(disabled)_
- Slave 2 Battery Volts  _(disabled)_
- Slave 2 Min Cell Volts  _(disabled)_
- Slave 2 Max Cell Volts  _(disabled)_
- Slave 2 Cycles  _(auto)_
- Slave 2 State of Health  _(auto)_
- Slave 2 In Power  _(auto)_
- Slave 2 Out Power  _(auto)_
- Slave 2 Battery level SOC  _(auto)_
- Status
- Status (Scheduled)

*Switches*
- Beeper
- USB Enabled
- AC Always On
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level
- Generator Auto Start Level
- Generator Auto Stop Level
- AC Charging Power

*Selects*
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> RIVER 2 Pro (API) <i>(sensors: 34, switches: 4, sliders: 4, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Main Full Capacity  _(disabled)_
- Main Remain Capacity  _(disabled)_
- State of Health
- Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- AC In Volts
- AC Out Volts
- Type-C In Power
- Solar In Current
- Solar In Voltage
- Solar In Power (energy:  _[Device Name]_ Solar In Energy)
- DC Out Power
- Type-C Out Power
- USB Out Power
- DC Mode
- MPPT Fault
- Charge Remaining Time
- Discharge Remaining Time
- Remaining Time
- Inv Out Temperature
- Cycles
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Battery Volts  _(disabled)_
- Min Cell Volts  _(disabled)_
- Max Cell Volts  _(disabled)_
- Status

*Switches*
- AC Enabled
- X-Boost Enabled
- DC (12V) Enabled
- Backup Reserve Enabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- AC Charging Power
- Backup Reserve Level

*Selects*
- DC (12V) Charge Current
- DC Mode
- Screen Timeout
- Unit Timeout
- AC Timeout

</p></details>

<details><summary> Smart Plug (API) <i>(sensors: 4, switches: 1, sliders: 1)</i> </summary>
<p>

*Sensors*
- Temperature
- Volts
- Current
- Power

*Switches*
- On

*Sliders (numbers)*
- Brightness

</p></details>

<details><summary> PowerStream (API) <i>(sensors: 58, sliders: 4, selects: 1)</i> </summary>
<p>

*Sensors*
- ESP Temperature
- Solar 1 Watts
- Solar 1 Input Potential
- Solar 1 Op Potential
- Solar 1 Current
- Solar 1 Temperature
- Solar 1 Relay Status
- Solar 1 Error Code  _(disabled)_
- Solar 1 Warning Code  _(disabled)_
- Solar 1 Status  _(disabled)_
- Solar 2 Watts
- Solar 2 Input Potential
- Solar 2 Op Potential
- Solar 2 Current
- Solar 2 Temperature
- Solar 2 Relay Status
- Solar 2 Error Code  _(disabled)_
- Solar 2 Warning Code  _(disabled)_
- Solar 2 Status  _(disabled)_
- Battery Type  _(disabled)_
- Battery Charge
- Battery Input Watts
- Battery Input Potential
- Battery Op Potential
- Battery Input Current
- Battery Temperature
- Charge Time
- Discharge Time
- Battery Error Code  _(disabled)_
- Battery Warning Code  _(disabled)_
- Battery Status  _(disabled)_
- LLC Input Potential  _(disabled)_
- LLC Op Potential  _(disabled)_
- LLC Temperature
- LLC Error Code  _(disabled)_
- LLC Warning Code  _(disabled)_
- LLC Status  _(disabled)_
- Inverter On/Off Status
- Inverter Output Watts
- Inverter Output Potential  _(disabled)_
- Inverter Op Potential
- Inverter Output Current
- Inverter Frequency
- Inverter Temperature
- Inverter Relay Status
- Inverter Error Code  _(disabled)_
- Inverter Warning Code  _(disabled)_
- Inverter Status  _(disabled)_
- Custom Load Power
- Smart Plug Loads
- Rated Power
- Lower Battery Limit  _(disabled)_
- Upper Battery Limit  _(disabled)_
- Wireless Error Code  _(disabled)_
- Wireless Warning Code  _(disabled)_
- LED Brightness  _(disabled)_
- Heartbeat Frequency  _(disabled)_
- Status

*Sliders (numbers)*
- Min Discharge Level
- Max Charge Level
- Brightness
- Custom Load Power

*Selects*
- Power supply mode

</p></details>

<details><summary> WAVE 2 (API) <i>(sensors: 27, sliders: 1, selects: 5)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Remain Capacity  _(disabled)_
- Battery Temperature
- Min Cell Temperature  _(disabled)_
- Max Cell Temperature  _(disabled)_
- Charge Remaining Time
- Discharge Remaining Time
- Condensation temperature  _(disabled)_
- Return air temperature in condensation zone  _(disabled)_
- Air outlet temperature  _(disabled)_
- Evaporation temperature  _(disabled)_
- Exhaust temperature  _(disabled)_
- Evaporation zone return air temperature  _(disabled)_
- Air outlet temperature  _(disabled)_
- Ambient temperature  _(disabled)_
- PV input power
- Battery output power
- PV charging power
- AC input power
- Power supply power
- System power
- Battery power
- Motor operating power
- Battery output power
- AC input power
- PV input power
- Status

*Sliders (numbers)*
- Set Temperature

*Selects*
- Wind speed
- Main mode
- Remote startup/shutdown
- Sub-mode
- Temperature unit

</p></details>

<details><summary> Delta Pro 3 (API) <i>(sensors: 31, switches: 8, sliders: 5, selects: 6)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Main Design Capacity  _(disabled)_
- Charging/Discharging State  _(disabled)_
- BMS Run State  _(disabled)_
- Battery Level
- Max Cell Temperature  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Charge Remaining Time
- Discharge Remaining Time
- Total Charging Time
- Total Discharging Time
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- AC In Power
- Real-time grid power
- AC Out Power
- 12V DC Output Power
- 24V DC Output Power
- Real-time low-voltage AC output power
- Real-time power of the low-voltage AC output port
- Solar High Voltage Input Power
- Solar Low Voltage Input Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- 5P8 Power I/O Port Power
- 4P8 Extra Battery Port 1 Power  _(auto)_
- 4P8 Extra Battery Port 2 Power  _(auto)_
- AC Input Frequency
- Status

*Switches*
- Beeper
- AC HV Output Enabled
- AC LV Output Enabled
- 12V DC Output Enabled
- 24V DC Output Enabled
- X-Boost Enabled
- AC Energy Saving Enabled
- Smart Generator Auto Start/Stop

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Smart Generator Start SOC
- Smart Generator Stop SOC
- AC Charging Power

*Selects*
- Screen Timeout
- AC Timeout
- DC Timeout
- Bluetooth Timeout
- Device Timeout
- AC Output Type

</p></details>

<details><summary> DELTA 3 Max Plus (API) <i>(sensors: 16, switches: 7, sliders: 3)</i> </summary>
<p>

*Sensors*
- Main Battery Level
- Battery Charging State
- Total In Power (energy:  _[Device Name]_ Total In Energy)
- Total Out Power (energy:  _[Device Name]_ Total Out Energy)
- AC In Power
- Solar In Power
- Solar 2 In Power
- DC Out Power
- Type-C (1) Out Power
- Type-C (2) Out Power
- Type-C (3) Out Power
- USB QC (1) Out Power
- USB QC (2) Out Power
- Charge Remaining Time
- Discharge Remaining Time
- Status (Scheduled)

*Switches*
- AC Output
- AC2 Output
- DC Output
- X-Boost Enabled
- Beeper
- Backup Reserve Enabled
- Bypass Output Disabled

*Sliders (numbers)*
- Max Charge Level
- Min Discharge Level
- Backup Reserve Level

</p></details>

<details><summary> Power Kits (API) <i>(sensors: 161, switches: 10, sliders: 1)</i> </summary>
<p>

### bbcin

*Sensors*
- DC Work Mode 1  _(disabled)_
- DC Work Mode 2  _(disabled)_
- DC In Hardware Type
- DC Online Pos  _(disabled)_
- DC In Energy for Day  _(disabled)_
- Disable Shake Control  _(disabled)_
- Is Car Moving  _(disabled)_
- DC In Event Code  _(disabled)_
- DC In Warning Code
- DC In Error Code
- DC In Battery Power
- DC In Battery Current
- DC In Battery Voltage
- DC Allow Discharge
- DC Discharge Energy  _(disabled)_
- DC In State
- DC In Power
- DC In Current
- DC In Voltage
- DC Charge Paused
- DC Charge Type
- DC Charge Max Current
- DC Charge Mode
- DC In L1 Current  _(disabled)_
- DC In L2 Current  _(disabled)_
- DC In HS1 Temperature
- DC In HS2 Temperature
- DC In PCB Temperature
- Alt. Cable Unit
- Alt. Cable Length
- Alt. Cable Voltage Limit
- Alt. Voltage Limit En

*Switches*
- Main DC Output

### bbcout

*Sensors*
- DC Out Current
- DC Out Power
- DC Out Battery Power
- DC 1 Out Battery Current  _(disabled)_
- DC 2 Out Battery Current  _(disabled)_
- DC Out Battery Voltage  _(disabled)_

### iclow

*Sensors*
- Main Battery Level
- BMS Error Code
- BMS Warning Code
- BMS Event Code  _(disabled)_
- BMS DC Temperature
- BMS Charge Discharge State  _(disabled)_
- BMS Charge Voltage  _(disabled)_
- BMS Charge Type  _(disabled)_
- BMS Charge In Type  _(disabled)_
- BMS Charge Flag  _(disabled)_
- BMS Max Charge Current  _(disabled)_
- BMS External Kit Type  _(disabled)_
- BMS Bus Current  _(disabled)_
- BMS Bus Voltage
- BMS LSPL Flag  _(disabled)_
- BMS Protect State
- BMS Battery Current  _(disabled)_
- Fan Level  _(disabled)_

*Switches*
- AC Output
- AC Charging

*Sliders (numbers)*
- AC Charging Power

### bpxxx

*Sensors*
- Ampere battery (SN)
- max Capacity battery (SN)
- State of Charge (soc) battery (SN)
- minimal cell voltage battery (SN)
- full cycle count battery (SN)
- current voltage battery (SN)
- current Capacity battery (SN)
- Charing power battery (SN)
- temperatur battery (SN)
- remaining time battery (SN)
- maximum cell voltage battery (SN)
- discharing power battery (SN)

### kitscc

*Sensors*
- Total In Power
- Solar Battery Current
- Solar Battery Voltage
- Solar (2) In Power
- Solar (2) In Voltage
- Solar (2) In Current
- Solar (2) Error Code
- Solar (2) Hot Out  _(disabled)_
- Solar (2) Input Flag  _(disabled)_
- Solar (2) Work Mode  _(disabled)_
- Solar (2) Enabled
- Solar (2) Event Code  _(disabled)_
- Solar (2) Warn Code
- Solar (2) Temperature
- Solar (3) In Power
- Solar (3) In Voltage
- Solar (3) In Current
- Solar (3) Error Code
- Solar (3) Hot Out  _(disabled)_
- Solar (3) Input Flag  _(disabled)_
- Solar (3) Work Mode  _(disabled)_
- Solar (3) Enabled
- Solar (3) Event Code  _(disabled)_
- Solar (3) Warn Code
- Solar (3) Temperature
- Solar Total Charge Current  _(disabled)_
- Solar Energy for Day  _(disabled)_

### lddc

*Sensors*
- Distributer DC Out Power
- DC Out 1
- DC Out 2
- DC Out 3
- DC Out 4
- DC Out 5
- DC Out 6
- DC Out 7
- DC Out 8
- DC Out 9
- DC Out 10
- DC Out 11
- DC Out 12
- DC Ampere Out 1
- DC Ampere Out 2
- DC Ampere Out 3
- DC Ampere Out 4
- DC Ampere Out 5
- DC Ampere Out 6
- DC Ampere Out 7
- DC Ampere Out 8
- DC Ampere Out 9
- DC Ampere Out 10
- DC Ampere Out 11
- DC Ampere Out 12
- Distributer - DC Temperature 1
- Distributer - DC Temperature 2
- DC Out Ch Relay  _(disabled)_
- DC Out Enabled
- DC Out Set Ch State  _(disabled)_
- DC Out Voltage

*Switches*
- DC Switch 1
- DC Switch 2
- DC Switch 3
- DC Switch 4
- DC Switch 5
- DC Switch 6

### ichigh

*Sensors*
- AC Out Voltage
- AC Out Current
- AC Inverter Type  _(disabled)_
- AC In Frequency
- AC In Power
- AC In Current
- AC In Voltage
- AC Out Enabled
- AC Inverter Temperature
- AC Out Power
- AC Outlet Power
- AC Outlet Current
- AC Config Out Frequency  _(disabled)_
- AC Out Frequency
- AC Standby Time  _(disabled)_
- AC Input Day Power  _(disabled)_
- AC Output Day Power  _(disabled)_

*Switches*
- Prioretize grid

### ldac

*Sensors*
- Distributer AC Out Power
- AC Out 1
- AC Out 2
- AC Out 3
- AC Out 4
- AC Out 5
- AC Out 6
- AC Ampere Out 1
- AC Ampere Out 2
- AC Ampere Out 3
- AC Ampere Out 4
- AC Ampere Out 5
- AC Ampere Out 6
- AC Inverter In Power
- AC Inverter In Voltage
- Distributer AC Temperature 1
- Distributer AC Temperature 2
- AC Charge State

</p></details>

<details><summary> Smart Meter (API) <i>(sensors: 23, binary_sensors: 5)</i> </summary>
<p>

*Sensors*
- Power Grid Global
- Power Grid L1  _(disabled)_
- Power Grid L2  _(disabled)_
- Power Grid L3  _(disabled)_
- Power Grid (L1) In Amps  _(disabled)_
- Power Grid (L2) In Amps  _(disabled)_
- Power Grid (L3) In Amps  _(disabled)_
- Power Grid (L1) Volts  _(disabled)_
- Power Grid (L2) Volts  _(disabled)_
- Power Grid (L3) Volts  _(disabled)_
- L1 Lifetime net usage  _(disabled)_
- L2 Lifetime net usage  _(disabled)_
- L3 Lifetime net usage  _(disabled)_
- Lifetime consumption
- Net energy consumption
- Lifetime delivery
- Timezone  _(disabled)_
- Grid connection power factor  _(disabled)_
- Grid connection state  _(disabled)_
- Country code  _(disabled)_
- Town code  _(disabled)_
- System group id  _(disabled)_
- Status

*Binary sensors*
- Flag L1  _(disabled)_
- Flag L2  _(disabled)_
- Flag L3  _(disabled)_
- Factory mode enabled  _(disabled)_
- Debug mode enabled  _(disabled)_

</p></details>

<details><summary> Stream AC (API) <i>(sensors: 55, switches: 5, sliders: 1)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time  _(disabled)_
- Battery Level
- Battery Level (CMS)  _(auto)_
- Stored Energy
- Max Charge Level
- Min Discharge Level
- Cycles
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV1 Volts  _(auto)_
- Power PV2 Volts  _(auto)_
- Power PV3 Volts  _(auto)_
- Power PV4 Volts  _(auto)_
- Power PV1 In Amps  _(auto)_
- Power PV2 In Amps  _(auto)_
- Power PV3 In Amps  _(auto)_
- Power PV4 In Amps  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time
- State of Health
- Power AC SYS
- Battery Temperature
- Battery Volts  _(disabled)_

*Switches*
- AC 1 On
- AC 2 On
- Operating mode - Self-powered
- Operating mode - AI Mode
- Feed-in control

*Sliders (numbers)*
- Backup Reserve Level

</p></details>

<details><summary> Stream PRO (API) <i>(sensors: 55, switches: 5, sliders: 1)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time  _(disabled)_
- Battery Level
- Battery Level (CMS)  _(auto)_
- Stored Energy
- Max Charge Level
- Min Discharge Level
- Cycles
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV1 Volts  _(auto)_
- Power PV2 Volts  _(auto)_
- Power PV3 Volts  _(auto)_
- Power PV4 Volts  _(auto)_
- Power PV1 In Amps  _(auto)_
- Power PV2 In Amps  _(auto)_
- Power PV3 In Amps  _(auto)_
- Power PV4 In Amps  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time
- State of Health
- Power AC SYS
- Battery Temperature
- Battery Volts  _(disabled)_

*Switches*
- AC 1 On
- AC 2 On
- Operating mode - Self-powered
- Operating mode - AI Mode
- Feed-in control

*Sliders (numbers)*
- Backup Reserve Level

</p></details>

<details><summary> Stream Ultra (API) <i>(sensors: 55, switches: 5, sliders: 1)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time  _(disabled)_
- Battery Level
- Battery Level (CMS)  _(auto)_
- Stored Energy
- Max Charge Level
- Min Discharge Level
- Cycles
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV1 Volts  _(auto)_
- Power PV2 Volts  _(auto)_
- Power PV3 Volts  _(auto)_
- Power PV4 Volts  _(auto)_
- Power PV1 In Amps  _(auto)_
- Power PV2 In Amps  _(auto)_
- Power PV3 In Amps  _(auto)_
- Power PV4 In Amps  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time
- State of Health
- Power AC SYS
- Battery Temperature
- Battery Volts  _(disabled)_

*Switches*
- AC 1 On
- AC 2 On
- Operating mode - Self-powered
- Operating mode - AI Mode
- Feed-in control

*Sliders (numbers)*
- Backup Reserve Level

</p></details>

<details><summary> Stream Ultra X (API) <i>(sensors: 55, switches: 5, sliders: 1)</i> </summary>
<p>

*Sensors*
- Cumulative Capacity Charge (mAh)  _(disabled)_
- Cumulative Energy Charge (Wh)
- Cumulative Capacity Discharge (mAh)  _(disabled)_
- Cumulative Energy Discharge (Wh)
- Charge Remaining Time  _(disabled)_
- Discharge Remaining Time  _(disabled)_
- Battery Level
- Battery Level (CMS)  _(auto)_
- Stored Energy
- Max Charge Level
- Min Discharge Level
- Cycles
- Design Capacity  _(disabled)_
- Power Battery SOC
- Full Capacity  _(disabled)_
- Power AC
- Power Volts  _(disabled)_
- In Power
- Max Cell Temperature  _(disabled)_
- Max Cell Volts  _(disabled)_
- Min Cell Temperature  _(disabled)_
- Min Cell Volts  _(disabled)_
- Out Power
- Power Battery
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 3  _(auto)_
- Power PV 4  _(auto)_
- Power PV1 Volts  _(auto)_
- Power PV2 Volts  _(auto)_
- Power PV3 Volts  _(auto)_
- Power PV4 Volts  _(auto)_
- Power PV1 In Amps  _(auto)_
- Power PV2 In Amps  _(auto)_
- Power PV3 In Amps  _(auto)_
- Power PV4 In Amps  _(auto)_
- Power PV Sum
- Power SCHUKO1  _(auto)_
- Power SCHUKO2  _(auto)_
- Power Grid
- Power Sys Load
- Power Sys Load From Battery
- Power Sys Load From Grid
- Power Sys Load From PV
- Real State of Health  _(disabled)_
- Remain Capacity  _(disabled)_
- Remaining Time
- State of Health
- Power AC SYS
- Battery Temperature
- Battery Volts  _(disabled)_

*Switches*
- AC 1 On
- AC 2 On
- Operating mode - Self-powered
- Operating mode - AI Mode
- Feed-in control

*Sliders (numbers)*
- Backup Reserve Level

</p></details>

<details><summary> Stream Microinverter (API) <i>(sensors: 14)</i> </summary>
<p>

*Sensors*
- Power AC
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power PV 1  _(auto)_
- Power PV 2  _(auto)_
- Power Volts  _(disabled)_
- Power PV1 Volts  _(auto)_
- Power PV2 Volts  _(auto)_
- Power In Amps  _(disabled)_
- Power PV1 In Amps  _(auto)_
- Power PV2 In Amps  _(auto)_
- Inverter NTC Temperature
- Grid Frequency
- Status

</p></details>

<details><summary> Smart Home Panel (API) <i>(sensors: 67, binary_sensors: 1, switches: 5, sliders: 6, selects: 11)</i> </summary>
<p>

*Sensors*
- Battery Level
- Battery 1 Level
- Battery 2 Level  _(disabled)_
- Remaining Time
- Battery 1 Charge Remaining Time  _(disabled)_
- Battery 2 Charge Remaining Time  _(disabled)_
- Battery 1 Discharge Remaining Time  _(disabled)_
- Battery 2 Discharge Remaining Time  _(disabled)_
- Battery 1 Temperature
- Battery 2 Temperature  _(disabled)_
- Battery 1 Input Power (energy:  _[Device Name]_ Battery 1 Input Energy)
- Battery 2 Input Power  _(disabled)_ (energy:  _[Device Name]_ Battery 2 Input Energy)
- Battery 1 Output Power (energy:  _[Device Name]_ Battery 1 Output Energy)
- Battery 2 Output Power  _(disabled)_ (energy:  _[Device Name]_ Battery 2 Output Energy)
- Power Grid Today
- Battery Today
- Power Grid Voltage
- Power Grid Frequency
- Battery 1 Current  _(disabled)_
- Battery 2 Current  _(disabled)_
- Circuit 1 Current  _(disabled)_
- Circuit 2 Current  _(disabled)_
- Circuit 3 Current  _(disabled)_
- Circuit 4 Current  _(disabled)_
- Circuit 5 Current  _(disabled)_
- Circuit 6 Current  _(disabled)_
- Circuit 7 Current  _(disabled)_
- Circuit 8 Current  _(disabled)_
- Circuit 9 Current  _(disabled)_
- Circuit 10 Current  _(disabled)_
- Breaker 1 Power (energy:  _[Device Name]_ Breaker 1 Energy)
- Breaker 2 Power (energy:  _[Device Name]_ Breaker 2 Energy)
- Breaker 3 Power (energy:  _[Device Name]_ Breaker 3 Energy)
- Breaker 4 Power (energy:  _[Device Name]_ Breaker 4 Energy)
- Breaker 5 Power (energy:  _[Device Name]_ Breaker 5 Energy)
- Breaker 6 Power (energy:  _[Device Name]_ Breaker 6 Energy)
- Breaker 7 Power (energy:  _[Device Name]_ Breaker 7 Energy)
- Breaker 8 Power (energy:  _[Device Name]_ Breaker 8 Energy)
- Breaker 9 Power (energy:  _[Device Name]_ Breaker 9 Energy)
- Breaker 10 Power (energy:  _[Device Name]_ Breaker 10 Energy)
- Breaker 1 Battery Power (energy:  _[Device Name]_ Breaker 1 Battery Energy)
- Breaker 1 Grid Power (energy:  _[Device Name]_ Breaker 1 Grid Energy)
- Breaker 2 Battery Power (energy:  _[Device Name]_ Breaker 2 Battery Energy)
- Breaker 2 Grid Power (energy:  _[Device Name]_ Breaker 2 Grid Energy)
- Breaker 3 Battery Power (energy:  _[Device Name]_ Breaker 3 Battery Energy)
- Breaker 3 Grid Power (energy:  _[Device Name]_ Breaker 3 Grid Energy)
- Breaker 4 Battery Power (energy:  _[Device Name]_ Breaker 4 Battery Energy)
- Breaker 4 Grid Power (energy:  _[Device Name]_ Breaker 4 Grid Energy)
- Breaker 5 Battery Power (energy:  _[Device Name]_ Breaker 5 Battery Energy)
- Breaker 5 Grid Power (energy:  _[Device Name]_ Breaker 5 Grid Energy)
- Breaker 6 Battery Power (energy:  _[Device Name]_ Breaker 6 Battery Energy)
- Breaker 6 Grid Power (energy:  _[Device Name]_ Breaker 6 Grid Energy)
- Breaker 7 Battery Power (energy:  _[Device Name]_ Breaker 7 Battery Energy)
- Breaker 7 Grid Power (energy:  _[Device Name]_ Breaker 7 Grid Energy)
- Breaker 8 Battery Power (energy:  _[Device Name]_ Breaker 8 Battery Energy)
- Breaker 8 Grid Power (energy:  _[Device Name]_ Breaker 8 Grid Energy)
- Breaker 9 Battery Power (energy:  _[Device Name]_ Breaker 9 Battery Energy)
- Breaker 9 Grid Power (energy:  _[Device Name]_ Breaker 9 Grid Energy)
- Breaker 10 Battery Power (energy:  _[Device Name]_ Breaker 10 Battery Energy)
- Breaker 10 Grid Power (energy:  _[Device Name]_ Breaker 10 Grid Energy)
- Battery 1 Power (energy:  _[Device Name]_ Battery 1 Energy)
- Battery 2 Power (energy:  _[Device Name]_ Battery 2 Energy)
- Circuits Combined Power (energy:  _[Device Name]_ Circuits Combined Energy)
- Circuits Battery Demand Power (energy:  _[Device Name]_ Circuits Battery Demand Energy)
- Circuits Grid Demand Power (energy:  _[Device Name]_ Circuits Grid Demand Energy)
- Battery Combined Power (energy:  _[Device Name]_ Battery Combined Energy)
- Status

*Binary sensors*
- Power Grid

*Switches*
- EPS Mode
- Scheduled Charge
- Alternating Charge
- Battery 1 Charge
- Battery 2 Charge

*Sliders (numbers)*
- Min Discharge Level
- Max Charge Level
- Scheduled Charge Battery Level
- Scheduled Charge Power
- Alternating Charge Battery Level
- Alternating Charge Power

*Selects*
- Circuit 1 Mode _(read-only)_
- Circuit 2 Mode _(read-only)_
- Circuit 3 Mode _(read-only)_
- Circuit 4 Mode _(read-only)_
- Circuit 5 Mode _(read-only)_
- Circuit 6 Mode _(read-only)_
- Circuit 7 Mode _(read-only)_
- Circuit 8 Mode _(read-only)_
- Circuit 9 Mode _(read-only)_
- Circuit 10 Mode _(read-only)_
- Scheduled Charge Battery

</p></details>

<details><summary> Smart Home Panel 2 (API) <i>(sensors: 28, binary_sensors: 2, switches: 20, sliders: 5, selects: 2)</i> </summary>
<p>

*Sensors*
- Status (Scheduled)
- AC In Power (energy:  _[Device Name]_ AC In Energy)
- AC Out Power (energy:  _[Device Name]_ AC Out Energy)
- Battery Level
- Discharge Remaining Time
- Power Grid Voltage  _(disabled)_
- Relay 1 Operation Count  _(disabled)_
- Relay 2 Operation Count  _(disabled)_
- Relay 3 Operation Count  _(disabled)_
- Relay 4 Operation Count  _(disabled)_
- Battery 1 Level  _(disabled)_
- Battery 2 Level  _(disabled)_
- Battery 3 Level  _(disabled)_
- Battery 1 Power  _(disabled)_ (energy:  _[Device Name]_ Battery 1 Energy)
- Battery 2 Power  _(disabled)_ (energy:  _[Device Name]_ Battery 2 Energy)
- Battery 3 Power  _(disabled)_ (energy:  _[Device Name]_ Battery 3 Energy)
- Breaker1 Power (energy:  _[Device Name]_ Breaker1 Energy)
- Breaker2 Power (energy:  _[Device Name]_ Breaker2 Energy)
- Breaker3 Power (energy:  _[Device Name]_ Breaker3 Energy)
- Breaker4 Power (energy:  _[Device Name]_ Breaker4 Energy)
- Breaker5 Power (energy:  _[Device Name]_ Breaker5 Energy)
- Breaker6 Power (energy:  _[Device Name]_ Breaker6 Energy)
- Breaker7 Power (energy:  _[Device Name]_ Breaker7 Energy)
- Breaker8 Power (energy:  _[Device Name]_ Breaker8 Energy)
- Breaker9 Power (energy:  _[Device Name]_ Breaker9 Energy)
- Breaker10 Power (energy:  _[Device Name]_ Breaker10 Energy)
- Breaker11 Power (energy:  _[Device Name]_ Breaker11 Energy)
- Breaker12 Power (energy:  _[Device Name]_ Breaker12 Energy)

*Binary sensors*
- Power Grid
- In Storm Mode

*Switches*
- EPS Mode
- Storm Guard
- Battery 1
- Battery 2
- Battery 3
- Battery 1 Force Charge
- Battery 2 Force Charge
- Battery 3 Force Charge
- Breaker 1
- Breaker 2
- Breaker 3
- Breaker 4
- Breaker 5
- Breaker 6
- Breaker 7
- Breaker 8
- Breaker 9
- Breaker 10
- Breaker 11
- Breaker 12

*Sliders (numbers)*
- Backup Reserve Level
- AC Charging Power
- Max Charge Level
- Generator Battery Charging Power
- Generator Max Output Power

*Selects*
- Operating Mode
- Generator Type

</p></details>

<details><summary> Power Ocean (API) <i>(sensors: 26)</i> </summary>
<p>

*Sensors*
- bpSoc
- pcsAPhase.vol
- pcsAPhase.amp
- pcsAPhase.actPwr
- pcsAPhase.reactPwr
- pcsAPhase.apparentPwr
- pcsBPhase.vol
- pcsBPhase.amp
- pcsBPhase.actPwr
- pcsBPhase.reactPwr
- pcsBPhase.apparentPwr
- pcsCPhase.vol
- pcsCPhase.amp
- pcsCPhase.actPwr
- pcsCPhase.reactPwr
- pcsCPhase.apparentPwr
- sysGridPwr
- sysLoadPwr
- bpPwr
- mpptPv1.pwr
- mpptPv1.amp
- mpptPv1.vol
- mpptPv2.pwr
- mpptPv2.amp
- mpptPv2.vol
- Status

</p></details>

