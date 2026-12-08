from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriorityNotificationsRequest(str, Enum):
    """The priority level of the notification. Valid values are HIGH and LOW. High priority notifications are displayed
    above low priority notifications."""

    HIGH = "HIGH"
    LOW = "LOW"

    __str__ = str.__str__


PriorityNotificationsRequestOrStr: TypeAlias = Annotated[
    PriorityNotificationsRequest | str, open_enum_validator(PriorityNotificationsRequest)
]
