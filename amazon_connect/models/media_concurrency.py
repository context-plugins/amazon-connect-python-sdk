from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cross_channel_behavior import CrossChannelBehavior, CrossChannelBehaviorDict
from .enums.channel_media_concurrency import ChannelMediaConcurrencyOrStr
from .workload_type_concurrency import WorkloadTypeConcurrency, WorkloadTypeConcurrencyDict


class MediaConcurrency(SdkBaseModel):
    channel: ChannelMediaConcurrencyOrStr = Field(alias="Channel")
    """The channels that agents can handle in the Contact Control Panel (CCP)."""

    concurrency: Optional[int] = Field(default=UNSET, alias="Concurrency")
    """The number of contacts an agent can have on a channel simultaneously. Valid Range for VOICE: Minimum value of 1.
    Maximum value of 1. Valid Range for CHAT: Minimum value of 1. Maximum value of 10. Valid Range for TASK: Minimum
    value of 1. Maximum value of 10."""

    cross_channel_behavior: Optional[CrossChannelBehavior] = Field(default=UNSET, alias="CrossChannelBehavior")
    workload_type_concurrencies: Optional[list[WorkloadTypeConcurrency]] = Field(
        default=UNSET, alias="WorkloadTypeConcurrencies"
    )
    """Defines the list of workload type concurrency configurations for a channel. When provided, enables granular
    concurrency control based on workload type values."""


class MediaConcurrencyDict(TypedDict):
    channel: ChannelMediaConcurrencyOrStr
    concurrency: NotRequired[int]
    cross_channel_behavior: NotRequired[CrossChannelBehaviorDict]
    workload_type_concurrencies: NotRequired[list[WorkloadTypeConcurrencyDict]]
