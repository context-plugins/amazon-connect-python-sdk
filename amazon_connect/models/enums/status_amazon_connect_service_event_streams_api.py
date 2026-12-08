from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceEventStreamsApi(str, Enum):
    """The status of enabling the Kinesis stream as a destination for export."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


StatusAmazonConnectServiceEventStreamsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceEventStreamsApi | str, open_enum_validator(StatusAmazonConnectServiceEventStreamsApi)
]
