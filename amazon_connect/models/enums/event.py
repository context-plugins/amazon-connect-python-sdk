from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Event(str, Enum):
    """Whether the profile joined or left the segment. The following are valid values: JOINED: The profile joined the
    segment. LEFT: The profile left the segment."""

    JOINED = "JOINED"
    LEFT = "LEFT"

    __str__ = str.__str__


EventOrStr: TypeAlias = Annotated[Event | str, open_enum_validator(Event)]
