from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_profile_manual_assignment_queue_config import (
    RoutingProfileManualAssignmentQueueConfig,
    RoutingProfileManualAssignmentQueueConfigDict,
)
from .routing_profile_queue_config import RoutingProfileQueueConfig, RoutingProfileQueueConfigDict


class RoutingProfilesAssociateQueuesRequest(SdkBaseModel):
    queue_configs: Optional[list[RoutingProfileQueueConfig]] = Field(default=UNSET, alias="QueueConfigs")
    """The queues to associate with this routing profile."""

    manual_assignment_queue_configs: Optional[list[RoutingProfileManualAssignmentQueueConfig]] = Field(
        default=UNSET, alias="ManualAssignmentQueueConfigs"
    )
    """The manual assignment queues to associate with this routing profile. For voice contacts, manual assignment
    supports only agent-first callback contacts. Chat, email, and task contacts are fully supported."""


class RoutingProfilesAssociateQueuesRequestDict(TypedDict):
    queue_configs: NotRequired[list[RoutingProfileQueueConfigDict]]
    manual_assignment_queue_configs: NotRequired[list[RoutingProfileManualAssignmentQueueConfigDict]]
