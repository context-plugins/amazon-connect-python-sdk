from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_profile_queue_reference import RoutingProfileQueueReference, RoutingProfileQueueReferenceDict


class RoutingProfilesDisassociateQueuesRequest(SdkBaseModel):
    queue_references: Optional[list[RoutingProfileQueueReference]] = Field(default=UNSET, alias="QueueReferences")
    """The queues to disassociate from this routing profile."""

    manual_assignment_queue_references: Optional[list[RoutingProfileQueueReference]] = Field(
        default=UNSET, alias="ManualAssignmentQueueReferences"
    )
    """The manual assignment queues to disassociate with this routing profile."""


class RoutingProfilesDisassociateQueuesRequestDict(TypedDict):
    queue_references: NotRequired[list[RoutingProfileQueueReferenceDict]]
    manual_assignment_queue_references: NotRequired[list[RoutingProfileQueueReferenceDict]]
