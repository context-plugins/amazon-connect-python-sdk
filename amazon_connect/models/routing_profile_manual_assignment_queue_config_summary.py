from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.channel_routing_profile_manual_assignment_queue_config_summary import (
    ChannelRoutingProfileManualAssignmentQueueConfigSummaryOrStr,
)


class RoutingProfileManualAssignmentQueueConfigSummary(SdkBaseModel):
    queue_id: str = Field(alias="QueueId")
    """The identifier for the queue."""

    queue_arn: str = Field(alias="QueueArn")
    """The Amazon Resource Name (ARN) of the queue."""

    queue_name: str = Field(alias="QueueName")
    """The name of the queue."""

    channel: ChannelRoutingProfileManualAssignmentQueueConfigSummaryOrStr = Field(alias="Channel")
    """The channels this queue supports. Valid Values: CHAT | TASK | EMAIL VOICE is not supported. The information shown
    below is incorrect. We're working to correct it."""


class RoutingProfileManualAssignmentQueueConfigSummaryDict(TypedDict):
    queue_id: str
    queue_arn: str
    queue_name: str
    channel: ChannelRoutingProfileManualAssignmentQueueConfigSummaryOrStr
