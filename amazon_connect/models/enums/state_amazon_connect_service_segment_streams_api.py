from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonConnectServiceSegmentStreamsApi(str, Enum):
    """The operational state of the destination stream. The following are valid values: RUNNING: The stream is
    associated and healthy. Segment membership events are being published. UNHEALTHY: The stream is associated but
    events cannot currently be published. See FailureReason for details. STOPPED: The stream is no longer publishing
    segment membership events."""

    RUNNING = "RUNNING"
    UNHEALTHY = "UNHEALTHY"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StateAmazonConnectServiceSegmentStreamsApiOrStr: TypeAlias = Annotated[
    StateAmazonConnectServiceSegmentStreamsApi | str, open_enum_validator(StateAmazonConnectServiceSegmentStreamsApi)
]
