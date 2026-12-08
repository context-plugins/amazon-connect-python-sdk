from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverrideType(str, Enum):
    """Whether the override will be defined as a standard or as a recurring event."""

    STANDARD = "STANDARD"
    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


OverrideTypeOrStr: TypeAlias = Annotated[OverrideType | str, open_enum_validator(OverrideType)]
