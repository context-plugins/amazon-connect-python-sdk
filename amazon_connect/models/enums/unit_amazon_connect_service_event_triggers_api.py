from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitAmazonConnectServiceEventTriggersApi(str, Enum):
    """The unit of time."""

    MINUTES = "MINUTES"
    HOURS = "HOURS"
    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"

    __str__ = str.__str__


UnitAmazonConnectServiceEventTriggersApiOrStr: TypeAlias = Annotated[
    UnitAmazonConnectServiceEventTriggersApi | str, open_enum_validator(UnitAmazonConnectServiceEventTriggersApi)
]
