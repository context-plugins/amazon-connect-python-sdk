from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayHoursOfOperationOverrideConfig(str, Enum):
    """The day that the hours of operation override applies to."""

    SUNDAY = "SUNDAY"
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"

    __str__ = str.__str__


DayHoursOfOperationOverrideConfigOrStr: TypeAlias = Annotated[
    DayHoursOfOperationOverrideConfig | str, open_enum_validator(DayHoursOfOperationOverrideConfig)
]
