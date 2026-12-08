from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .routing_profile_queue_reference import RoutingProfileQueueReference, RoutingProfileQueueReferenceDict


class RoutingProfileQueueConfig(SdkBaseModel):
    queue_reference: RoutingProfileQueueReference = Field(alias="QueueReference")
    priority: int = Field(alias="Priority")
    """The order in which contacts are to be handled for the queue. For more information, see Queues: priority and
    delay."""

    delay: int = Field(alias="Delay")
    """The delay, in seconds, a contact should be in the queue before they are routed to an available agent. For more
    information, see Queues: priority and delay in the Connect Customer Administrator Guide."""


class RoutingProfileQueueConfigDict(TypedDict):
    queue_reference: RoutingProfileQueueReferenceDict
    priority: int
    delay: int
