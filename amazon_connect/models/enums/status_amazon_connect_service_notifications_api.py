from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceNotificationsApi(str, Enum):
    """The new status for the notification. Valid values are READ, UNREAD, and HIDDEN."""

    READ = "READ"
    UNREAD = "UNREAD"
    HIDDEN = "HIDDEN"

    __str__ = str.__str__


StatusAmazonConnectServiceNotificationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceNotificationsApi | str, open_enum_validator(StatusAmazonConnectServiceNotificationsApi)
]
