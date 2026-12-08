from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.channel_routing_profile_queue_reference import ChannelRoutingProfileQueueReferenceOrStr


class RoutingProfileQueueReference(SdkBaseModel):
    queue_id: str = Field(alias="QueueId")
    """The identifier for the queue."""

    channel: ChannelRoutingProfileQueueReferenceOrStr = Field(alias="Channel")
    """The channels agents can handle in the Contact Control Panel (CCP) for this routing profile."""


class RoutingProfileQueueReferenceDict(TypedDict):
    queue_id: str
    channel: ChannelRoutingProfileQueueReferenceOrStr
