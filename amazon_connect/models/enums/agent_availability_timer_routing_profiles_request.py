from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentAvailabilityTimerRoutingProfilesRequest(str, Enum):
    """Whether agents with this routing profile will have their routing order calculated based on longest idle time or
    time since their last inbound contact."""

    TIME_SINCE_LAST_ACTIVITY = "TIME_SINCE_LAST_ACTIVITY"
    TIME_SINCE_LAST_INBOUND = "TIME_SINCE_LAST_INBOUND"

    __str__ = str.__str__


AgentAvailabilityTimerRoutingProfilesRequestOrStr: TypeAlias = Annotated[
    AgentAvailabilityTimerRoutingProfilesRequest | str,
    open_enum_validator(AgentAvailabilityTimerRoutingProfilesRequest),
]
