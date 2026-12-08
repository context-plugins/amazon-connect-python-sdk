from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cross_channel_workload_behavior import CrossChannelWorkloadBehavior, CrossChannelWorkloadBehaviorDict


class WorkloadTypeConcurrency(SdkBaseModel):
    workload_type: str = Field(alias="WorkloadType")
    """The value of the workload type."""

    concurrency: int = Field(alias="Concurrency")
    """The maximum number of contacts an agent can handle simultaneously for a specific channel and workload type
    combination. Valid Range for VOICE: Minimum value of 1. Maximum value of 1. Valid Range for CHAT: Minimum value of
    1. Maximum value of 10. Valid Range for TASK: Minimum value of 1. Maximum value of 10."""

    cross_channel_workload_behavior: Optional[CrossChannelWorkloadBehavior] = Field(
        default=UNSET, alias="CrossChannelWorkloadBehavior"
    )


class WorkloadTypeConcurrencyDict(TypedDict):
    workload_type: str
    concurrency: int
    cross_channel_workload_behavior: NotRequired[CrossChannelWorkloadBehaviorDict]
