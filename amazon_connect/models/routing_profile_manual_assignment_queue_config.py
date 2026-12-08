from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .routing_profile_queue_reference import RoutingProfileQueueReference, RoutingProfileQueueReferenceDict


class RoutingProfileManualAssignmentQueueConfig(SdkBaseModel):
    queue_reference: RoutingProfileQueueReference = Field(alias="QueueReference")


class RoutingProfileManualAssignmentQueueConfigDict(TypedDict):
    queue_reference: RoutingProfileQueueReferenceDict
