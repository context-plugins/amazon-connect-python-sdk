from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimerType(str, Enum):
    """The type of timer. IDLE indicates the timer applies for considering a human chat participant as idle.
    DISCONNECT_NONCUSTOMER indicates the timer applies to automatically disconnecting a chat participant due to
    idleness."""

    IDLE = "IDLE"
    DISCONNECT_NONCUSTOMER = "DISCONNECT_NONCUSTOMER"

    __str__ = str.__str__


TimerTypeOrStr: TypeAlias = Annotated[TimerType | str, open_enum_validator(TimerType)]
