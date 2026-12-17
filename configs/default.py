"""Default hardware and MIDI configuration for the four-switch foot controller."""

from utils.neopixelmanager import Pulse, Solid, Off, Wave
from utils.midi import ControlChange
from midi_controller import MidiMap, PatternMap, ValueParam
from control_hardware import ControlAction, LEDMode

# Main loop interval (ms)
UPDATE_INTERVAL = 5

# TM1637 Display GPIO
P_TM1637_DIO = 18
P_TM1637_CLK = 19
TM_1637_BRIGHTNESS = 2

# NeoPixels: data pin (GPIO), pixels per strip, number of strips
P_NP = 22
NP_STRIP_LEN = 8
NP_STRIP_NUM = 4

# Foot switch pins (GPIO), in the order used by CONTROLS_MAP
P_CONTROLS = [6, 7, 8, 9]

# Encoder pins (GPIO)
P_ROTARY_CLK = 2
P_ROTARY_DT = 3
P_ROTARY_SW = 4

# Extra button pins (GPIO): preset up, preset down
P_MENU_BUTTONS = [10, 11]

# USB MIDI device name shown on the host
MIDI_PRODUCT_STR = "Pico Midi Controller"

# How long (ms) a command message stays on the display
DISPLAY_HANG_MS = 500

# Send a mode message every time a snap message is sent
SEND_MODE_MSG = False

# Snap (1-8) active at start-up and after every preset change
DEFAULT_SNAP = 5


# Each entry is any Message (e.g. ControlChange, ProgramChange) and carries
# its own channel. The channel argument is the default for value targets.
MIDI_MAP = MidiMap(
    channel=0,
    snap_mode=ControlChange(0, controller=20, value=1),
    snap_1=ControlChange(0, controller=21, value=1),
    snap_2=ControlChange(0, controller=22, value=1),
    snap_3=ControlChange(0, controller=23, value=1),
    snap_4=ControlChange(0, controller=24, value=1),
    snap_5=ControlChange(0, controller=25, value=1),
    snap_6=ControlChange(0, controller=26, value=1),
    snap_7=ControlChange(0, controller=27, value=1),
    snap_8=ControlChange(0, controller=28, value=1),
    preset_mode=ControlChange(0, controller=29, value=1),
    preset_up=ControlChange(0, controller=30, value=1),
    preset_down=ControlChange(0, controller=31, value=1),
    looper_ro=ControlChange(0, controller=85, value=1),
    looper_sp=ControlChange(0, controller=86, value=1),
    looper_clear=ControlChange(0, controller=87, value=1),
    looper_undo=ControlChange(0, controller=88, value=1),
    stomp_1_on=ControlChange(0, controller=111, value=127),
    stomp_1_off=ControlChange(0, controller=111, value=1),
    stomp_2_on=ControlChange(0, controller=112, value=127),
    stomp_2_off=ControlChange(0, controller=112, value=1),
    stomp_3_on=ControlChange(0, controller=113, value=127),
    stomp_3_off=ControlChange(0, controller=113, value=1),
    stomp_4_on=ControlChange(0, controller=114, value=127),
    stomp_4_off=ControlChange(0, controller=114, value=1),
)

PATTERN_MAP = PatternMap(
    snap_active_1=Wave((0, 0, 6), (0, 0, 60), period_ms=4000, spread=1),  # Blue
    snap_active_2=Wave((2, 0, 4), (20, 0, 40), period_ms=2000, spread=1),  # Purple
    snap_active_3=Wave((6, 0, 0), (60, 0, 0), period_ms=4000, spread=1),  # Red
    snap_active_4=Wave((5, 0, 1), (50, 0, 10), period_ms=2000, spread=1),  # Pink
    snap_active_5=Wave((0, 0, 6), (0, 0, 60), period_ms=4000, spread=1),  # Blue
    snap_active_6=Wave((2, 0, 4), (20, 0, 40), period_ms=2000, spread=1),  # Purple
    snap_active_7=Wave((6, 0, 0), (60, 0, 0), period_ms=4000, spread=1),  # Red
    snap_active_8=Wave((5, 0, 1), (50, 0, 10), period_ms=2000, spread=1),  # Pink
    snap_passive=Off(),
    looper_empty=Off(),
    looper_stopped=Solid((0, 40, 0)),  # Green
    looper_playing=Wave((3, 3, 0), (30, 30, 0), period_ms=2000, spread=1),  # Yellow
    looper_recording=Wave((6, 0, 0), (60, 0, 0), period_ms=2000, spread=1),  # Red
    looper_overdubbing=Wave((6, 0, 0), (60, 0, 0), period_ms=2000, spread=1),  # Red
    stomp_1=Solid((0, 50, 0)),  # Green
    stomp_2=Solid((50, 25, 0)),  # Amber
    stomp_3=Solid((0, 40, 40)),  # Cyan
    stomp_4=Solid((40, 0, 40)),  # Magenta
)

# One row per pin in P_CONTROLS: [action_pressed, action_short, action_long]
CONTROLS_MAP = [
    [ControlAction.NONE, ControlAction.SNAP_5_6, ControlAction.NONE],
    [ControlAction.NONE, ControlAction.SNAP_7_8, ControlAction.NONE],
    [ControlAction.NONE, ControlAction.SNAP_3_4, ControlAction.NONE],
    [ControlAction.NONE, ControlAction.SNAP_1_2, ControlAction.NONE],
]

# Keyword arguments for each further ControlButton, created after the foot switches
EXTRA_BUTTONS = [
    {
        "pin": P_ROTARY_SW,
        "action_pressed": ControlAction.VALUE_DISP,
        "action_long": ControlAction.VALUE_TOGGLE,
    },
    {"pin": P_MENU_BUTTONS[0], "action_pressed": ControlAction.PRESET_UP},
    {"pin": P_MENU_BUTTONS[1], "action_pressed": ControlAction.PRESET_DOWN},
]

# LED mode for each NeoPixel group, in order
LED_MAP = [
    LEDMode.SNAP_5_6,
    LEDMode.SNAP_7_8,
    LEDMode.SNAP_3_4,
    LEDMode.SNAP_1_2,
]


# Rotary encoder value targets
VALUE_PARAMS = [
    ValueParam(
        label="V", cc=7, min_value=0, max_value=127, initial=100, step=1
    ),  # Volume
    # ValueParam(label="A", cc=12, min_value=0, max_value=127, initial=0),  # Param A
    # ValueParam(label="B", cc=13, min_value=0, max_value=127, initial=0),  # Param B
]
