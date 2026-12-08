from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelWorkloadBehaviorType(str, Enum):
    """Specifies the routing behavior for an agent handling their current channel and workload type."""

    ROUTE_CURRENT_CHANNEL_CURRENT_WORKLOADTYPE_ONLY = "ROUTE_CURRENT_CHANNEL_CURRENT_WORKLOADTYPE_ONLY"
    ROUTE_CURRENT_CHANNEL_ANY_WORKLOADTYPE_ONLY = "ROUTE_CURRENT_CHANNEL_ANY_WORKLOADTYPE_ONLY"
    ROUTE_ANY_CHANNEL_ANY_WORKLOAD_TYPE = "ROUTE_ANY_CHANNEL_ANY_WORKLOAD_TYPE"

    __str__ = str.__str__


ChannelWorkloadBehaviorTypeOrStr: TypeAlias = Annotated[
    ChannelWorkloadBehaviorType | str, open_enum_validator(ChannelWorkloadBehaviorType)
]
