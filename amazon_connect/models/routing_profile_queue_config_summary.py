from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.channel_amazon_connect_service_queues_api import ChannelAmazonConnectServiceQueuesApiOrStr


class RoutingProfileQueueConfigSummary(SdkBaseModel):
    queue_id: str = Field(alias="QueueId")
    """The identifier for the queue."""

    queue_arn: str = Field(alias="QueueArn")
    """The Amazon Resource Name (ARN) of the queue."""

    queue_name: str = Field(alias="QueueName")
    """The name of the queue."""

    priority: int = Field(alias="Priority")
    """The order in which contacts are to be handled for the queue. For more information, see Queues: priority and
    delay."""

    delay: int = Field(alias="Delay")
    """The delay, in seconds, that a contact should be in the queue before they are routed to an available agent. For
    more information, see Queues: priority and delay in the Connect Customer Administrator Guide."""

    channel: ChannelAmazonConnectServiceQueuesApiOrStr = Field(alias="Channel")
    """The channels this queue supports."""


class RoutingProfileQueueConfigSummaryDict(TypedDict):
    queue_id: str
    queue_arn: str
    queue_name: str
    priority: int
    delay: int
    channel: ChannelAmazonConnectServiceQueuesApiOrStr
