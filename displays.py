"""Display back-ends that turn controller state and the latest action into output."""

from tm1637 import TM1637
from control_hardware import ControlAction


class Display:
    """Base class for display back-ends. Subclasses decide what to show."""

    def show_state(self, action: ControlAction, preset: int, snap: int):
        """Renders the display for the current state.

        Args:
            action (ControlAction): Action reported this update, or
                ControlAction.NONE.
            preset (int): Current preset number (1-based).
            snap (int): Current snap number (1-8).
        """
        raise NotImplementedError

    def show_error(self, code: int):
        """Shows a configuration error code (see ConfigError)."""
        raise NotImplementedError


class Tm1637Display(Display):
    """Four-digit TM1637 display showing "pp s": preset (right aligned)
    and snap. Writes only when the text changes."""

    def __init__(self, tm: TM1637, brightness: int = 3):
        """
        Args:
            tm (TM1637): Display driver.
            brightness (int, optional): Brightness (0-7). Defaults to 3.
        """
        self._tm = tm
        self._shown: str = None
        tm.brightness(brightness)

    def _write(self, text: str):
        if text != self._shown:
            self._tm.show(text)
            self._shown = text

    def show_state(self, action: ControlAction, preset: int, snap: int):
        """Shows "pp s". The action is currently unused.

        Raises:
            ValueError: If preset exceeds 99, which does not fit.
        """
        if not 0 <= preset <= 99:
            raise ValueError("preset does not fit the display: {!r}".format(preset))
        self._write("{:>2d} {:d}".format(preset, snap))

    def show_error(self, code: int):
        """Shows "E<code>", e.g. "E003"."""
        self._write("E{:03d}".format(code))
