DC_MODE_OPTIONS = {
    "Auto": 0,
    "Solar Recharging": 1,
    "Car Recharging": 2,
}

DC_MODE_LABELS = {code: label for label, code in DC_MODE_OPTIONS.items()}

DC_ICONS = {
    "Auto": None,
    "MPPT": "mdi:solar-power",
    "DC": "mdi:current-dc",
}

# River 2 family FT307 MPPT/DC diagnostic bitmask. EcoFlow exposes these as
# internal rail/input warnings; the integration keeps them diagnostic-only.
FT307_FAULTS = {
    1: {
        "title": "DC input overvoltage",
        "hint": "Input voltage is above the supported DC/solar range.",
    },
    2: {
        "title": "DC input undervoltage",
        "hint": "Input voltage is below the supported DC/solar range.",
    },
    4: {
        "title": "DC input overcurrent",
        "hint": "Input current is above the supported DC/solar range.",
    },
    8: {
        "title": "DC input overtemperature",
        "hint": "MPPT/DC input path reports overtemperature.",
    },
    16: {
        "title": "DC input reverse polarity",
        "hint": "Check DC input polarity before reconnecting the source.",
    },
    4096: {
        "title": "No active DC input",
        "hint": "Auxiliary idle/no-input warning; ignored when voltage/current/power are idle.",
    },
}

SCREEN_TIMEOUT_OPTIONS = {
    "Never": 0,
    "10 sec": 10,
    "30 sec": 30,
    "1 min": 60,
    "5 min": 300,
    "30 min": 1800,
}

ENERGY_STRATEGY_OPTIONS = {
    "Standard": 0,
    "Self-Powered": 1,
    "Scheduled": 2,
    "TOU": 3,
}

AC_CHARGE_MODE_OPTIONS = {
    "Auto": 1,
    "Silent": 2,
    "Custom": 0,
}

UNIT_TIMEOUT_OPTIONS = {
    "Never": 0,
    "30 min": 30,
    "1 hr": 60,
    "2 hr": 120,
    "4 hr": 240,
    "6 hr": 360,
    "12 hr": 720,
    "24 hr": 1440
}

UNIT_TIMEOUT_OPTIONS_LIMITED = {
    "Never": 0,
    "30 min": 30,
    "1 hr": 60,
    "2 hr": 120,
    "6 hr": 360,
    "12 hr": 720
}

AC_TIMEOUT_OPTIONS = {
    "Never": 0,
    "30 min": 30,
    "1 hr": 60,
    "2 hr": 120,
    "4 hr": 240,
    "6 hr": 360,
    "12 hr": 720,
    "24 hr": 1440,
}

AC_TIMEOUT_OPTIONS_LIMITED = {
    "Never": 0,
    "2 hr": 120,
    "4 hr": 240,
    "6 hr": 360,
    "12 hr": 720,
    "24 hr": 1440,
}

DC_TIMEOUT_OPTIONS = {
    "Never": 0,
    "30 min": 30,
    "1 hr": 60,
    "2 hr": 120,
    "4 hr": 240,
    "6 hr": 360,
    "12 hr": 720,
    "24 hr": 1440,
}

DC_TIMEOUT_OPTIONS_LIMITED = {
    "Never": 0,
    "2 hr": 120,
    "4 hr": 240,
    "6 hr": 360,
    "12 hr": 720,
    "24 hr": 1440,
}

DC_CHARGE_CURRENT_OPTIONS = {
    "4A": 4000,
    "6A": 6000,
    "8A": 8000
}

MAIN_MODE_OPTIONS = {
    "Cool": 0,
    "Heat": 1,
    "Fan": 2
}

FAN_MODE_OPTIONS = {
    "Low": 0,
    "Medium": 1,
    "High": 2
}

REMOTE_MODE_OPTIONS = {
    "Startup": 1,
    "Standby": 2,
    "Shutdown": 3
}

POWER_SUB_MODE_OPTIONS = {
    "Max": 0,
    "Sleep": 1,
    "Eco": 2,
    "Manual": 3
}

TEMP_UNIT_OPTIONS = {
    "Celsius": 0,
    "Fahrenheit": 1
}

POWER_SUPPLY_PRIORITY_OPTIONS = {
    "Prioritize power supply": 0,
    "Prioritize power storage": 1
}
CUSTOM_LOAD_POWER = "Custom Load Power"

UTC_TIMEZONE = "Timezone"
UTC_TIMEZONE_ID = "Timezone name"

COUNTRY_CODE = "Country code"
TOWN_CODE = "Town code"
SYSTEM_GROUP_ID = "System group id"

FACTORY_MODE = "Factory mode enabled"
DEBUG_MODE = "Debug mode enabled"

COMBINED_BATTERY_LEVEL = "Battery Level"
COMBINED_BATTERY_LEVEL_F32 = "Battery Level (Precise)"
BATTERY_CHARGING_STATE = "Battery Charging State"

ATTR_DESIGN_CAPACITY = "Design Capacity (mAh)"
ATTR_FULL_CAPACITY = "Full Capacity (mAh)"
SOLAR_AND_ALT_IN_POWER = "Total In Power"
ATTR_REMAIN_CAPACITY = "Remain Capacity (mAh)"
MAIN_DESIGN_CAPACITY = "Main Design Capacity"
ALT_1_IN_POWER = "Alt (1) In Power"
MAIN_FULL_CAPACITY = "Main Full Capacity"
MAIN_REMAIN_CAPACITY = "Main Remain Capacity"
SLAVE_DESIGN_CAPACITY = "Slave Design Capacity"
SLAVE_FULL_CAPACITY = "Slave Full Capacity"
SLAVE_REMAIN_CAPACITY = "Slave Remain Capacity"
SLAVE_N_DESIGN_CAPACITY = "Slave %i Design Capacity"
SLAVE_N_FULL_CAPACITY = "Slave %i Full Capacity"
SLAVE_N_REMAIN_CAPACITY = "Slave %i Remain Capacity"

MAIN_BATTERY_LEVEL = "Main Battery Level"
MAIN_BATTERY_LEVEL_F32 = "Main Battery Level (Precise)"
MAIN_BATTERY_CURRENT = "Main Battery Current"
POWER_DIFFERENCE = "Power Difference"
TOTAL_IN_POWER = "Total In Power"
SOLAR_IN_POWER = "Solar In Power"
SOLAR_1_IN_POWER = "Solar (1) In Power"
SOLAR_2_IN_POWER = "Solar (2) In Power"
SOLAR_1_IN_VOLTS = "Solar (1) In Volts"
SOLAR_2_IN_VOLTS = "Solar (2) In Volts"
SOLAR_1_IN_AMPS = "Solar (1) In Amps"
SOLAR_2_IN_AMPS = "Solar (2) In Amps"
AC_IN_POWER = "AC In Power"
AC_IN_VOLT = "AC In Volts"
DC_BATTERY_POWER = "DC Battery Power"
AC_OUT_VOLT = "AC Out Volts"

TYPE_C_IN_POWER = "Type-C In Power"
SOLAR_IN_CURRENT = "Solar In Current"
SOLAR_IN_VOLTAGE = "Solar In Voltage"
SOLAR_IN_ENERGY = "Solar In Energy"
CHARGE_AC_ENERGY = "Battery Charge Energy from AC"
CHARGE_DC_ENERGY = "Battery Charge Energy from DC"
DISCHARGE_AC_ENERGY = "Battery Discharge Energy to AC"
DISCHARGE_DC_ENERGY = "Battery Discharge Energy to DC"

TOTAL_OUT_POWER = "Total Out Power"
AC_OUT_POWER = "AC Out Power"
DC_OUT_POWER = "DC Out Power"
DC_OUT_VOLTAGE = "DC Out Voltage"
DC_CAR_OUT_POWER = "DC Car Out Power"
DC_ANDERSON_OUT_POWER = "DC Anderson Out Power"

TYPEC_OUT_POWER = "Type-C Out Power"
TYPEC_1_OUT_POWER = "Type-C (1) Out Power"
TYPEC_2_OUT_POWER = "Type-C (2) Out Power"
USB_OUT_POWER = "USB Out Power"
USB_1_OUT_POWER = "USB (1) Out Power"
USB_2_OUT_POWER = "USB (2) Out Power"
USB_3_OUT_POWER = "USB (3) Out Power"

USB_QC_1_OUT_POWER = "USB QC (1) Out Power"
USB_QC_2_OUT_POWER = "USB QC (2) Out Power"

REMAINING_TIME = "Remaining Time"
CHARGE_REMAINING_TIME = "Charge Remaining Time"
DISCHARGE_REMAINING_TIME = "Discharge Remaining Time"

CYCLES = "Cycles"
SOH = "State of Health"
REAL_SOH = "Real State of Health"

SLAVE_BATTERY_LEVEL = "Slave Battery Level"
SLAVE_N_BATTERY_LEVEL = "Slave %i Battery Level"
SLAVE_N_BATTERY_LEVEL_F32 = "Slave %i Battery Level (Precise)"

SLAVE_BATTERY_TEMP = "Slave Battery Temperature"
SLAVE_N_BATTERY_TEMP = "Slave %i Battery Temperature"

SLAVE_MIN_CELL_TEMP = "Slave Min Cell Temperature"
SLAVE_MAX_CELL_TEMP = "Slave Max Cell Temperature"

SLAVE_N_MIN_CELL_TEMP = "Slave %i Min Cell Temperature"
SLAVE_N_MAX_CELL_TEMP = "Slave %i Max Cell Temperature"

SLAVE_CYCLES = "Slave Cycles"
SLAVE_N_CYCLES = "Slave %i Cycles"
SLAVE_SOH = "Slave State of Health"
SLAVE_N_SOH = "Slave %i State of Health"

SLAVE_IN_POWER = "Slave In Power"
SLAVE_N_IN_POWER = "Slave %i In Power"

SLAVE_OUT_POWER = "Slave Out Power"
SLAVE_N_OUT_POWER = "Slave %i Out Power"

SLAVE_BATTERY_VOLT = "Slave Battery Volts"
SLAVE_MIN_CELL_VOLT = "Slave Min Cell Volts"
SLAVE_MAX_CELL_VOLT = "Slave Max Cell Volts"

SLAVE_N_BATTERY_VOLT = "Slave %i Battery Volts"
SLAVE_N_MIN_CELL_VOLT = "Slave %i Min Cell Volts"
SLAVE_N_MAX_CELL_VOLT = "Slave %i Max Cell Volts"
SLAVE_N_BATTERY_CURRENT = "Slave %i Battery Current"
SLAVE_N_BATTERY_LEVEL_SOC = "Slave %i Battery level SOC"

MAX_CHARGE_LEVEL = "Max Charge Level"
MIN_DISCHARGE_LEVEL = "Min Discharge Level"
BACKUP_RESERVE_LEVEL = "Backup Reserve Level"
BACKUP_RESERVE_SOC = "Backup Reserve SOC"
AC_CHARGING_POWER = "AC Charging Power"
SCREEN_TIMEOUT = "Screen Timeout"
UNIT_TIMEOUT = "Unit Timeout"
AC_TIMEOUT = "AC Timeout"
DC_TIMEOUT = "DC (12V) Timeout"
DC_CHARGE_CURRENT = "DC (12V) Charge Current"
ENERGY_STRATEGY = "Energy Strategy"
AC_CHARGE_MODE = "AC Charging Mode"
GEN_AUTO_START_LEVEL = "Generator Auto Start Level"
GEN_AUTO_STOP_LEVEL = "Generator Auto Stop Level"
GEN_BAT_CHARGING_POWER = "Generator Battery Charging Power"
GEN_MAX_OUTPUT_POWER = "Generator Max Output Power"
GEN_TYPE = "Generator Type"
GEN_TYPE_OPTIONS = {
    "Not Set": 0,
    "Single-Phase (120V)": 1,
    "Split-Phase (240V)": 2,
}

POWER = "Power"
MAX_POWER = "Max Power"
ENERGY = "Energy"
CURRENT = "Current"
MAX_CURRENT = "Max Current"
MODE_ON = "On"
MODE_AC1_ON = "AC 1 On"
MODE_AC2_ON = "AC 2 On"
BRIGHTNESS = "Brightness"
BEEPER = "Beeper"
USB_ENABLED = "USB Enabled"
AC_ENABLED = "AC Enabled"
BYPASS_AC = "Bypass AC auto start"
DC_ENABLED = "DC (12V) Enabled"
XBOOST_ENABLED = "X-Boost Enabled"
AC_ALWAYS_ENABLED = "AC Always On"
PV_PRIO = "Prio Solar Charging"
BP_ENABLED = "Backup Reserve Enabled"
GRID_BYPASS = "Grid Bypass"
AUTO_FAN_SPEED = "Auto Fan Speed"
AC_SLOW_CHARGE = "AC Slow Charging"

DC_MODE = "DC Mode"

TEMPERATURE = "Temperature"
BATTERY_TEMP = "Battery Temperature"
MIN_CELL_TEMP = "Min Cell Temperature"
MAX_CELL_TEMP = "Max Cell Temperature"
INV_IN_TEMP = "Inverter Inside Temperature"
INV_OUT_TEMP = "Inverter Outside Temperature"
DC_CAR_OUT_TEMP = "DC Temperature"
USB_C_TEMP = "USB C Temperature"
ATTR_MIN_CELL_TEMP = MIN_CELL_TEMP
ATTR_MAX_CELL_TEMP = MAX_CELL_TEMP

VOLT = "Volts"
BATTERY_VOLT = "Battery Volts"
MIN_CELL_VOLT = "Min Cell Volts"
MAX_CELL_VOLT = "Max Cell Volts"
ATTR_MIN_CELL_VOLT = MIN_CELL_VOLT
ATTR_MAX_CELL_VOLT = MAX_CELL_VOLT

BATTERY_AMP = "Battery Current"
SLAVE_BATTERY_AMP = "Slave Battery Current"
BATTERY_LEVEL_SOC = "Battery level SOC"

FAN_MODE = "Wind speed"
MAIN_MODE = "Main mode"
REMOTE_MODE = "Remote startup/shutdown"
POWER_SUB_MODE = "Sub-mode"
TEMP_UNIT = "Temperature unit"


# Smart Meter
SMART_METER_POWER_GLOBAL = "Power Grid Global"
SMART_METER_POWER_L1 = "Power Grid L1"
SMART_METER_POWER_L2 = "Power Grid L2"
SMART_METER_POWER_L3 = "Power Grid L3"
SMART_METER_IN_AMPS_L1 = "Power Grid (L1) In Amps"
SMART_METER_IN_AMPS_L2 = "Power Grid (L2) In Amps"
SMART_METER_IN_AMPS_L3 = "Power Grid (L3) In Amps"
SMART_METER_VOLT_L1 = "Power Grid (L1) Volts"
SMART_METER_VOLT_L2 = "Power Grid (L2) Volts"
SMART_METER_VOLT_L3 = "Power Grid (L3) Volts"
SMART_METER_FLAG_L1 = "Flag L1"
SMART_METER_FLAG_L2 = "Flag L2"
SMART_METER_FLAG_L3 = "Flag L3"
SMART_METER_RECORD_TODAY_ACTIVE_L1 = "L1 Lifetime net usage"
SMART_METER_RECORD_TODAY_ACTIVE_L2 = "L2 Lifetime net usage"
SMART_METER_RECORD_TODAY_ACTIVE_L3 = "L3 Lifetime net usage"
SMART_METER_RECORD_ENERGY_L1_DAILY = "L1 net energy daily"
SMART_METER_RECORD_ENERGY_L2_DAILY = "L2 net energy daily"
SMART_METER_RECORD_ENERGY_L3_DAILY = "L3 net energy daily"
SMART_METER_RECORD_ACTIVE_TODAY = "Lifetime consumption"
SMART_METER_RECORD_LIFETIME_ENERGY_CONSUMPTION = "Lifetime consumption"
SMART_METER_RECORD_LIFETIME_ENERGY_DELIVERY = "Lifetime delivery"
SMART_METER_RECORD_NET_ENERGY_CONSUMPTION = "Net energy consumption"
SMART_METER_GRID_CONNECTION_POWER_FACTOR = "Grid connection power factor"
SMART_METER_GRID_CONNECTION_STATE = "Grid connection state"

# Stream AC
STREAM_POWER_AC = "Power AC" # <0 import from home to battery / >0 export from battery to home
STREAM_POWER_VOL = "Power Volts" # <0 import from home to battery / >0 export from battery to home
STREAM_POWER_AMP = "Power In Amps"
STREAM_POWER_AC_SYS = "Power AC SYS" # <0 import from home to battery / >0 export from battery to home
STREAM_POWER_PV_1 = "Power PV 1"
STREAM_POWER_PV_2 = "Power PV 2"
STREAM_POWER_PV_3 = "Power PV 3"
STREAM_POWER_PV_4 = "Power PV 4"
STREAM_IN_AMPS_PV_1 = "Power PV1 In Amps"
STREAM_IN_AMPS_PV_2 = "Power PV2 In Amps"
STREAM_IN_AMPS_PV_3 = "Power PV3 In Amps"
STREAM_IN_AMPS_PV_4 = "Power PV4 In Amps"
STREAM_IN_VOL_PV_1 = "Power PV1 Volts"
STREAM_IN_VOL_PV_2 = "Power PV2 Volts"
STREAM_IN_VOL_PV_3 = "Power PV3 Volts"
STREAM_IN_VOL_PV_4 = "Power PV4 Volts"
STREAM_POWER_PV_SUM = "Power PV Sum"
STREAM_GET_SYS_LOAD = "Power Sys Load" # powGetSysLoad
STREAM_GET_SYS_LOAD_FROM_BP = "Power Sys Load From Battery" # powGetSysLoadFromBp
STREAM_GET_SYS_LOAD_FROM_GRID = "Power Sys Load From Grid" # powGetSysLoadFromGrid
STREAM_GET_SYS_LOAD_FROM_PV = "Power Sys Load From PV" # powGetSysLoadFromPv
STREAM_GET_SCHUKO1 = "Power SCHUKO1" # powGetSchuko1
STREAM_GET_SCHUKO2 = "Power SCHUKO2" # powGetSchuko2
STREAM_POWER_GRID = "Power Grid" # power from smart meter or shelly
STREAM_POWER_BATTERY = "Power Battery" # <0 discharge battery / >0 charge batterie
STREAM_POWER_BATTERY_SOC = "Power Battery SOC" # <0 discharge battery / >0 charge batterie
STREAM_BATTERY_LEVEL = "Battery Level"
STREAM_CMS_BATTERY_LEVEL = "Battery Level (CMS)"
STREAM_DESIGN_CAPACITY = "Design Capacity"
STREAM_FULL_CAPACITY = "Full Capacity"
STREAM_REMAIN_CAPACITY = "Remain Capacity"
STREAM_STORED_ENERGY = "Stored Energy"
STREAM_STR_BATTERY_LEVEL = "Battery Level %s "
STREAM_STR_DESIGN_CAPACITY = "Design Capacity %s "
STREAM_STR_FULL_CAPACITY = "Full Capacity %s "
STREAM_STR_REMAIN_CAPACITY = "Remain Capacity %s "
STREAM_IN_POWER = "In Power"
STREAM_STR_IN_POWER = "In Power %s"
STREAM_OUT_POWER = "Out Power"
STREAM_STR_OUT_POWER = "Out Power %s"
STREAM_OPERATION_MODE_SELF_POWERED = "Operating mode - Self-powered"
STREAM_OPERATION_MODE_AI_MODE = "Operating mode - AI Mode"
STREAM_FEED_IN_CONTROL = "Feed-in control"
# Stream AC — historical data sensors (HTTP API, updated every 15 minutes)
STREAM_HISTORY_ENERGY_INDEPENDENCE_TODAY = "Energy Independence (Today)"
STREAM_HISTORY_ENERGY_INDEPENDENCE_YEAR = "Energy Independence (Year)"
STREAM_HISTORY_ENVIRONMENTAL_IMPACT_TODAY = "Environmental Impact (Today)"
STREAM_HISTORY_ENVIRONMENTAL_IMPACT_CUMULATIVE = "Environmental Impact (Cumulative)"
STREAM_HISTORY_TOTAL_SOLAR_SAVINGS_TODAY = "Solar Energy Savings (Today)"
STREAM_HISTORY_TOTAL_SOLAR_SAVINGS_CUMULATIVE = "Solar Energy Savings (Cumulative)"
STREAM_HISTORY_SOLAR_GENERATED_TODAY = "Solar-Generated Energy (Today)"
STREAM_HISTORY_SOLAR_GENERATED_CUMULATIVE = "Solar-Generated Energy (Cumulative)"
STREAM_HISTORY_ELECTRICITY_CONSUMPTION_TODAY = "Electricity Consumption (Today)"
STREAM_HISTORY_ELECTRICITY_CONSUMPTION_CUMULATIVE = "Electricity Consumption (Cumulative)"
STREAM_HISTORY_GRID_IMPORT_TODAY = "Grid Import (Today)"
STREAM_HISTORY_GRID_IMPORT_CUMULATIVE = "Grid Import (Cumulative)"
STREAM_HISTORY_GRID_EXPORT_TODAY = "Grid Export (Today)"
STREAM_HISTORY_GRID_EXPORT_CUMULATIVE = "Grid Export (Cumulative)"
STREAM_HISTORY_BATTERY_CHARGE_TODAY = "Battery Charge (Today)"
STREAM_HISTORY_BATTERY_CHARGE_CUMULATIVE = "Battery Charge (Cumulative)"
STREAM_HISTORY_BATTERY_DISCHARGE_TODAY = "Battery Discharge (Today)"
STREAM_HISTORY_BATTERY_DISCHARGE_CUMULATIVE = "Battery Discharge (Cumulative)"

# Stream Microinverter (BK-series, internal/App API)
STREAM_GRID_CONNECTION_STATUS = "Grid Connection Status"
STREAM_WIFI_RSSI = "WiFi Signal Strength"
STREAM_FEED_GRID_MODE_POW_LIMIT = "Feed-in Power Limit"
STREAM_FEED_GRID_MODE_POW_MAX = "Feed-in Power Max"

# Stream AC 5000 (SN prefix "ES22", internal/App API)
# >0 charging, <0 discharging -- opposite to STREAM_POWER_AC, hence its own name.
STREAM_AC5000_GRID_PORT_POWER = "Grid Port Power"
STREAM_AC5000_BATTERY_POWER = "Battery Power"
# Currently-allowed charge power; tapers as the pack fills, not a fixed rating.
STREAM_AC5000_CHARGE_POWER_LIMIT = "Charge Power Limit"
STREAM_AC5000_MAX_DISCHARGE_POWER = "Max Discharge Power"
STREAM_AC5000_BMS_BATTERY_LEVEL = "Battery Level (BMS)"
# The raw pack scale, which reads above the app-facing level near empty.
STREAM_AC5000_PACK_BATTERY_LEVEL = "Battery Level (pack)"
# Off when the P1 link is down and every Power Grid reading is stale.
STREAM_AC5000_METER_LINK = "P1 Meter Link"
# Controls. Names follow the EcoFlow app's own wording ("net power in/out").
STREAM_AC5000_NET_POWER_IN = "Net Power In Limit"
STREAM_AC5000_NET_POWER_OUT = "Net Power Out Limit"
STREAM_AC5000_AC_OUTPUT = "AC Output"
STREAM_AC5000_XBOOST = "X-Boost"
STREAM_AC5000_UPS = "UPS Mode"
STREAM_AC5000_WORK_MODE = "Work Mode"
STREAM_AC5000_WORK_MODE_OPTIONS = {"Self-powered": 0, "Intelligent": 1, "Scheduled": 2}

ACCU_CHARGE_CAP = "Cumulative Capacity Charge (mAh)"
ACCU_CHARGE_ENERGY = "Cumulative Energy Charge (Wh)"
ACCU_DISCHARGE_CAP = "Cumulative Capacity Discharge (mAh)"
ACCU_DISCHARGE_ENERGY = "Cumulative Energy Discharge (Wh)"

SLAVE_N_ACCU_CHARGE_CAP = "Slave %i Cumulative Capacity Charge (mAh)"
SLAVE_N_ACCU_CHARGE_ENERGY = "Slave %i Cumulative Energy Charge (Wh)"
SLAVE_N_ACCU_DISCHARGE_CAP = "Slave %i Cumulative Capacity Discharge (mAh)"
SLAVE_N_ACCU_DISCHARGE_ENERGY = "Slave %i Cumulative Energy Discharge (Wh)"

# Delta Pro Ultra
PIO_PORT_CHARGING_POWER = "Power I/O Port Charging Power"                         
PIO_PORT_N_POWER = "Power I/O Port %i Power"                                      
PIO_PORT_N_CHARGE_REMAINING_TIME = "Power I/O Port %i Charge Remaining Time"      
PIO_PORT_N_DISCHARGE_REMAINING_TIME = "Power I/O Port %i Discharge Remaining Time"
PIO_PORT_IN_POWER = "Power I/O Port Input Power"             
PIO_PORT_IN_CURRENT = "Power I/O Port Input Current"         
PIO_PORT_IN_VOLTAGE = "Power I/O Port Input Voltage"         
PIO_PORT_OUT_POWER = "Power I/O Port Output Power"           
PIO_PORT_OUT_CURRENT = "Power I/O Port Output Current"       
PIO_PORT_OUT_VOLTAGE = "Power I/O Port Output Voltage"       
PIO_PORT_OUT_FREQ = "Power I/O Port Output Frequency"        
PIO_PORT_INPUT_TYPE = "Power I/O Port Input Type"            
AC_N_OUT_POWER = "AC (%i) Out Power"                         
AC_N_OUT_CURRENT = "AC (%i) Out Current"                     
AC_N_OUT_VOLTAGE = "AC (%i) Out Voltage"                     
AC_N_OUT_FREQ = "AC (%i) Out Frequency"                      
WIRELESS_4G_ENABLED = "Wireless 4G Enabled"                  
WIRELESS_4G_REGISTERED = "Wireless 4G Resgistered"           
WIRELESS_4G_ERROR_CODE = "Wireless 4G Error Code"            
WIRELESS_4G_DATA_MAX = "Wireless 4G Data Max"                
WIRELESS_4G_DATA_REMAINING = "Wireless 4G Data Remaining"    
WIRELESS_4G_SIM_ID = "Wireless 4G SIM ID"                    
INTERNET_CONNECTION_TYPE = "Internet Connection Type"        
BATTERY_COUNT = "Battery Count"                              
BATTERY_AUTO_HEATING_ENABLED = "Battery Auto-Heating Enabled"
ERROR_CODE = "Error Code"                      
AC_IN_CURRENT = "AC In Current"                

# Smart Home Panel

POWER_GRID = "Power Grid"
POWER_GRID_TODAY = "Power Grid Today"
BATTERY_TODAY = "Battery Today"
EPS_MODE = "EPS Mode"
SCHEDULED_CHARGE = "Scheduled Charge"
SCHEDULED_CHARGE_BATTERY = "Scheduled Charge Battery"
SCHEDULED_CHARGE_BATTERY_LEVEL = "Scheduled Charge Battery Level"
SCHEDULED_CHARGE_POWER = "Scheduled Charge Power"
ALTERNATING_CHARGE = "Alternating Charge"
ALTERNATING_CHARGE_BATTERY_LEVEL = "Alternating Charge Battery Level"
ALTERNATING_CHARGE_POWER = "Alternating Charge Power"

SCHEDULED_CHARGE_BATTERY_OPTIONS = {
    "Battery 1": [1, 0],
    "Battery 2": [0, 1],
    "Both": [1, 1],
}
POWER_GRID_VOLTAGE = "Power Grid Voltage"
POWER_GRID_FREQUENCY = "Power Grid Frequency"

BATTERY_N_CHARGE = "Battery %i Charge"
BATTERY_N_LEVEL = "Battery %i Level"
BATTERY_N_CHARGE_REMAINING_TIME = "Battery %i Charge Remaining Time"
BATTERY_N_DISCHARGE_REMAINING_TIME = "Battery %i Discharge Remaining Time"
BATTERY_N_TEMP = "Battery %i Temperature"
BATTERY_N_IN_POWER = "Battery %i Input Power"
BATTERY_N_OUT_POWER = "Battery %i Output Power"
BATTERY_N_CURRENT = "Battery %i Current"
CIRCUIT_N_CURRENT = "Circuit %i Current"
BREAKER_N_POWER = "Breaker %i Power"

#Smart Home Panel 2

STORM_GUARD = "Storm Guard"
IN_STORM_MODE = "In Storm Mode"
BATTERY = "Battery"
BATTERY_N_POWER = "Battery %i Power"
BATTERY_N_FORCE_CHARGE = "Battery %i Force Charge"

RELAY_N_OPERATION_COUNT = "Relay %i Operation Count"
SMART_BACKUP_MODE = "Operating Mode"

SMART_BACKUP_MODE_OPTIONS = {
    "None": 0,
    "TOU" : 1,
    "Self-powered" : 2,
    "Scheduled tasks": 3
}

# Alternator 800W
ALTERNATOR_OPERATION_MODE_OPTIONS = {
    "Charge": 1,
    "Battery Maintenance": 2,
    "Reverse Charge": 3,
}

ALTERNATOR_IN_POWER = "Alternator In Power"
ALTERNATOR_STATION_POWER = "Station Power"
ALTERNATOR_RATED_POWER = "Alternator Rated Power"
ALTERNATOR_BAT_SOC = "Station Battery Charge"
ALTERNATOR_CAR_BAT_VOLT = "Car Battery Voltage"
ALTERNATOR_TEMP = "Alternator Temperature"
ALTERNATOR_WIFI_RSSI = "WiFi Signal Strength"
ALTERNATOR_CHARGE_REMAINING = "Charge Remaining Time"
ALTERNATOR_DISCHARGE_REMAINING = "Discharge Remaining Time"
ALTERNATOR_START_VOLTAGE = "Car Battery Start Voltage"
ALTERNATOR_POWER_LIMIT = "Charging Power Limit"
ALTERNATOR_CHARGE_CURRENT_LIMIT = "Charge Current Limit"
ALTERNATOR_REVERSE_CHARGE_CURRENT_LIMIT = "Reverse Charge Current Limit"
ALTERNATOR_CHARGE_CURRENT_MAX = "Charge Current Max"
ALTERNATOR_REVERSE_CHARGE_CURRENT_MAX = "Reverse Charge Current Max"
ALTERNATOR_OPERATION_MODE = "Operation Mode"
ALTERNATOR_ENABLED = "Charging Enabled"
ALTERNATOR_CABLE_LENGTH = "Extension Cable Length"

# Wave 3
SELF_CONSUMPTION_POWER = "Self Consumption Power"
WATER_LEVEL = "Water Level"
POWER_OFF_DELAY_REMAINING_TIME = "Power Off Delay Remaining"
AMBIENT_TEMPERATURE = "Ambient Temperature"
INDOOR_SUPPLY_AIR_TEMP = "Indoor Supply Air Temp"
CONDENSER_TEMP = "Condenser Temp"
EVAPORATOR_TEMP = "Evaporator Temp"
SCREEN_BRIGHTNESS = "Screen Brightness"
AUTO_DRAINAGE = "Auto Drain"
AUTO_OFF_TIMEOUT = "Auto-Off Timeout"

# River 3 extras
LED_MODE = "LED Mode"
LED_MODE_OPTIONS = {"Off": 0, "Dim": 1, "Bright": 2, "SOS": 3}
CALENDAR_SOH = "Calendar State of Health"
CYCLE_SOH = "Cycle State of Health"
CELL_VOLT_MIN = "Cell Voltage Min"
CELL_VOLT_MAX = "Cell Voltage Max"
CELL_VOLT_DIFF = "Cell Voltage Difference"
CELL_N_VOLT = "Cell %i Voltage"
BALANCE_STATE = "Balance State"
BMS_ERROR_CODE = "BMS Error Code"
BMS_ALL_ERROR_CODE = "BMS All Error Code"
BMS_FAULT = "BMS Fault"
BMS_ALL_FAULT = "BMS All Fault"
BMS_WARNING_STATE = "BMS Warning State"
INVERTER_ERROR_CODE = "Inverter Error Code"
PD_ERROR_CODE = "PD Error Code"
MPPT_FAULT_CODE = "MPPT Fault Code"
OVERLOAD_STATE = "Overload State"
BATTERY_PACK_VOLT = "Battery Pack Volts"
AC_OUT_FREQ = "AC Out Frequency"
AC_OUT_POWER_LIMIT = "AC Output Power Limit"
QUIET_CHARGING_POWER = "Quiet Charging Power"
BMS_MOSFET_TEMP = "BMS MOSFET Temperature"
FAN_LEVEL = "Fan Level"
BATTERY_FULL_CAPACITY = "Battery Full Capacity"
BATTERY_REMAIN_CAPACITY = "Battery Remaining Capacity"
