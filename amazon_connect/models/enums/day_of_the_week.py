from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayOfTheWeek(str, Enum):
    """The day when the Identity Resolution Job should run every week."""

    SUNDAY = "SUNDAY"
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"

    __str__ = str.__str__


DayOfTheWeekOrStr: TypeAlias = Annotated[DayOfTheWeek | str, open_enum_validator(DayOfTheWeek)]
