"""Status display interface and its TM1637 four-digit implementation."""

import time
from tm1637 import TM1637
from managers import ValueParam


class Display:
    """Interface between MidiController and a physical display. Subclasses
    decide for themselves what to show and when."""

    def refresh(
        self,
        preset: int,
        snap: int,
        value_param: ValueParam = None,
        now: int = None,
    ):
        """Updates the display. Called every control cycle.

        Args:
            preset (int): Current preset number, from 1.
            snap (int): Current snap number, 1 to 8.
            value_param (ValueParam, optional): Value target selected or
                changed during this cycle, or None if no value command was
                handled.
            now (int, optional): Time in milliseconds, as time.ticks_ms().
                Defaults to the current time.
        """
        raise NotImplementedError

    def show_error(self, code: int):
        """Shows an error code. Called once, immediately before the
        controller halts.

        Args:
            code (int): Error code, e.g. a ConfigError value.
        """
        raise NotImplementedError


class Tm1637Display(Display):
    """Four-digit, seven-segment TM1637 display. Shows "pp s" (preset right
    aligned, then snap), a value target for a short time after it is
    touched, and a latched error code."""

    # The preset field is two characters wide.
    _MAX_PRESET = 99

    def __init__(self, tm: TM1637, hang_ms: int = 1000, brightness: int = 3):
        """
        Args:
            tm (TM1637): Display driver.
            hang_ms (int, optional): How long a value read-out stays shown
                after the target was last touched, in milliseconds.
                Defaults to 1000.
            brightness (int, optional): Brightness, 0 to 7. Defaults to 3.
        """
        self._tm = tm
        self._hang_ms = hang_ms
        self._value_param: ValueParam = None
        self._value_until: int = 0
        self._error: bool = False
        # Text last written, so the bit-banged bus is only used on change.
        self._shown: str = None
        tm.brightness(brightness)
        self._write("    ")

    def refresh(
        self,
        preset: int,
        snap: int,
        value_param: ValueParam = None,
        now: int = None,
    ):
        """Shows "pp s", or the value target for hang_ms after it was last
        touched. Presets above 99 show as 99. No effect once an error is
        shown."""
        if self._error:
            return
        if now is None:
            now = time.ticks_ms()

        if value_param is not None:
            self._value_param = value_param
            self._value_until = time.ticks_add(now, self._hang_ms)

        param = self._value_param
        if param is not None and time.ticks_diff(now, self._value_until) < 0:
            text = "{}{:3d}".format(param.label, param.value)
        else:
            self._value_param = None
            text = "{:>2d} {:d}".format(min(preset, self._MAX_PRESET), snap)
        self._write(text)

    def show_error(self, code: int):
        """Shows "E<code>" and keeps it; refresh() no longer changes the
        display."""
        self._error = True
        self._write("E{:03d}".format(code))

    def _write(self, text: str):
        if text != self._shown:
            self._tm.show(text)
            self._shown = text
