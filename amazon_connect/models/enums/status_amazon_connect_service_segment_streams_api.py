from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceSegmentStreamsApi(str, Enum):
    """The subscription status of the segment. The following are valid values: STARTING: The segment is being prepared
    to publish membership events. RUNNING: The segment is actively publishing membership events to the stream. STOPPED:
    The segment has stopped publishing membership events. FAILED: The segment failed to publish membership events."""

    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonConnectServiceSegmentStreamsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceSegmentStreamsApi | str, open_enum_validator(StatusAmazonConnectServiceSegmentStreamsApi)
]
