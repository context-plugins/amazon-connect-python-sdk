from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_workload_behavior_type import ChannelWorkloadBehaviorTypeOrStr


class CrossChannelWorkloadBehavior(SdkBaseModel):
    channel_workload_behavior_type: Optional[ChannelWorkloadBehaviorTypeOrStr] = Field(
        default=UNSET, alias="ChannelWorkloadBehaviorType"
    )
    """Specifies the routing behavior for an agent handling their current channel and workload type."""


class CrossChannelWorkloadBehaviorDict(TypedDict):
    channel_workload_behavior_type: NotRequired[ChannelWorkloadBehaviorTypeOrStr]
