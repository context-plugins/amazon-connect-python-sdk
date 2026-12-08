from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonConnectServiceEventStreamsApi(str, Enum):
    """The operational state of destination stream for export."""

    RUNNING = "RUNNING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StateAmazonConnectServiceEventStreamsApiOrStr: TypeAlias = Annotated[
    StateAmazonConnectServiceEventStreamsApi | str, open_enum_validator(StateAmazonConnectServiceEventStreamsApi)
]
