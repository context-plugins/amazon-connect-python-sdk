from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitAmazonConnectServiceSubscriptionsApi(str, Enum):
    """The unit for the interval. The following are valid values: HOURLY: The interval is measured in hours."""

    HOURLY = "HOURLY"

    __str__ = str.__str__


UnitAmazonConnectServiceSubscriptionsApiOrStr: TypeAlias = Annotated[
    UnitAmazonConnectServiceSubscriptionsApi | str, open_enum_validator(UnitAmazonConnectServiceSubscriptionsApi)
]
