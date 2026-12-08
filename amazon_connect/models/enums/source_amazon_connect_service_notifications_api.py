from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceAmazonConnectServiceNotificationsApi(str, Enum):
    """The source that created the notification. Valid values are CUSTOMER, RULES, and SYSTEM."""

    CUSTOMER = "CUSTOMER"
    RULES = "RULES"
    SYSTEM = "SYSTEM"

    __str__ = str.__str__


SourceAmazonConnectServiceNotificationsApiOrStr: TypeAlias = Annotated[
    SourceAmazonConnectServiceNotificationsApi | str, open_enum_validator(SourceAmazonConnectServiceNotificationsApi)
]
