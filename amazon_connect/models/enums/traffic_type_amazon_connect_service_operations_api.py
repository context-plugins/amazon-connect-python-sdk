from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficTypeAmazonConnectServiceOperationsApi(str, Enum):
    """Denotes the class of traffic. Only the CAMPAIGN traffic type is supported."""

    GENERAL = "GENERAL"
    CAMPAIGN = "CAMPAIGN"

    __str__ = str.__str__


TrafficTypeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    TrafficTypeAmazonConnectServiceOperationsApi | str,
    open_enum_validator(TrafficTypeAmazonConnectServiceOperationsApi),
]
