from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NotificationStatus(str, Enum):
    """The status of the notification for this user. Valid values are READ, UNREAD, and HIDDEN."""

    READ = "READ"
    UNREAD = "UNREAD"
    HIDDEN = "HIDDEN"

    __str__ = str.__str__


NotificationStatusOrStr: TypeAlias = Annotated[NotificationStatus | str, open_enum_validator(NotificationStatus)]
