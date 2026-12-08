from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentAvailabilityTimer(str, Enum):
    """Whether agents with this routing profile will have their routing order calculated based on time since their last
    inbound contact or longest idle time."""

    TIME_SINCE_LAST_ACTIVITY = "TIME_SINCE_LAST_ACTIVITY"
    TIME_SINCE_LAST_INBOUND = "TIME_SINCE_LAST_INBOUND"

    __str__ = str.__str__


AgentAvailabilityTimerOrStr: TypeAlias = Annotated[
    AgentAvailabilityTimer | str, open_enum_validator(AgentAvailabilityTimer)
]
