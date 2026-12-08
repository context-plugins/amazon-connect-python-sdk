from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Day(str, Enum):
    """The day that the hours of operation applies to."""

    SUNDAY = "SUNDAY"
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"

    __str__ = str.__str__


DayOrStr: TypeAlias = Annotated[Day | str, open_enum_validator(Day)]
