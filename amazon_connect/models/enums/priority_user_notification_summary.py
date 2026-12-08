from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriorityUserNotificationSummary(str, Enum):
    """The priority level of the notification."""

    URGENT = "URGENT"
    HIGH = "HIGH"
    LOW = "LOW"

    __str__ = str.__str__


PriorityUserNotificationSummaryOrStr: TypeAlias = Annotated[
    PriorityUserNotificationSummary | str, open_enum_validator(PriorityUserNotificationSummary)
]
