"""
Install dependencies:
mpremote mip install usb-device-midi neopixel
mpremote mip install github:mcauser/micropython-tm1637
mpremote fs cp -r lib_common :/lib
"""

from machine import Pin
from utils.neopixelmanager import NeoPixelManager
import time
from tm1637 import TM1637
from utils.midi import MidiUsb
from midi_controller import MidiController
from display import Tm1637Display
from control_hardware import ControlButton, ControlEncoder, ControlAction

# Active configuration: change this line to select a profile from configs/
from configs import default as config

_REQUIRED = (
    "UPDATE_INTERVAL",
    "P_TM1637_DIO",
    "P_TM1637_CLK",
    "P_NP",
    "NP_STRIP_LEN",
    "NP_STRIP_NUM",
    "P_CONTROLS",
    "P_ROTARY_CLK",
    "P_ROTARY_DT",
    "MIDI_PRODUCT_STR",
    "MIDI_MAP",
    "PATTERN_MAP",
    "CONTROLS_MAP",
    "EXTRA_BUTTONS",
    "LED_MAP",
    "SEND_MODE_MSG",
    "DEFAULT_SNAP",
    "VALUE_PARAMS",
    "DISPLAY_HANG_MS",
)

_missing = [name for name in _REQUIRED if not hasattr(config, name)]
if _missing:
    raise ValueError("Configuration is missing: " + ", ".join(_missing))
if len(config.CONTROLS_MAP) != len(config.P_CONTROLS):
    raise ValueError(
        "CONTROLS_MAP has {} rows but P_CONTROLS has {} pins".format(
            len(config.CONTROLS_MAP), len(config.P_CONTROLS)
        )
    )

controls = []
for pin, (pressed, short, long_) in zip(config.P_CONTROLS, config.CONTROLS_MAP):
    controls.append(
        ControlButton(
            pin=pin,
            action_pressed=pressed,
            action_short=short,
            action_long=long_,
        )
    )
for kwargs in config.EXTRA_BUTTONS:
    controls.append(ControlButton(**kwargs))

control_encoder = ControlEncoder(dt_pin=config.P_ROTARY_DT, clk_pin=config.P_ROTARY_CLK)

display = Tm1637Display(
    TM1637(clk=Pin(config.P_TM1637_CLK), dio=Pin(config.P_TM1637_DIO)),
    hang_ms=config.DISPLAY_HANG_MS,
    brightness=config.TM_1637_BRIGHTNESS,
)

np_array = NeoPixelManager(
    pin_id=config.P_NP, n=config.NP_STRIP_LEN * config.NP_STRIP_NUM
)
for i in range(config.NP_STRIP_NUM):
    np_array.add_subset(config.NP_STRIP_LEN)

# Without USB MIDI support (e.g. in a simulator), MIDI messages are printed
midi_usb = None
try:
    midi_usb = MidiUsb(product_str=config.MIDI_PRODUCT_STR)
except (RuntimeError, OSError) as err:
    print("USB MIDI unavailable ({}); printing MIDI messages instead".format(err))

midi_controller = MidiController(
    control_buttons=controls,
    np=np_array,
    display=display,
    midi_map=config.MIDI_MAP,
    midi_usb=midi_usb,
    pattern_map=config.PATTERN_MAP,
    send_mode_msg=config.SEND_MODE_MSG,
    led_map=config.LED_MAP,
    control_encoder=control_encoder,
    value_params=config.VALUE_PARAMS,
    default_snap=config.DEFAULT_SNAP,
)

while True:
    midi_controller.update()
    time.sleep_ms(config.UPDATE_INTERVAL)
