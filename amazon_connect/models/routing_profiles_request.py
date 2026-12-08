from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.agent_availability_timer_routing_profiles_request import AgentAvailabilityTimerRoutingProfilesRequestOrStr
from .media_concurrency import MediaConcurrency, MediaConcurrencyDict
from .routing_profile_manual_assignment_queue_config import (
    RoutingProfileManualAssignmentQueueConfig,
    RoutingProfileManualAssignmentQueueConfigDict,
)
from .routing_profile_queue_config import RoutingProfileQueueConfig, RoutingProfileQueueConfigDict


class RoutingProfilesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the routing profile. Must not be more than 127 characters."""

    description: str = Field(alias="Description")
    """Description of the routing profile. Must not be more than 250 characters."""

    default_outbound_queue_id: str = Field(alias="DefaultOutboundQueueId")
    """The default outbound queue for the routing profile."""

    queue_configs: Optional[list[RoutingProfileQueueConfig]] = Field(default=UNSET, alias="QueueConfigs")
    """The inbound queues associated with the routing profile. If no queue is added, the agent can make only outbound
    calls. The limit of 10 array members applies to the maximum number of RoutingProfileQueueConfig objects that can be
    passed during a CreateRoutingProfile API request. It is different from the quota of 50 queues per routing profile
    per instance that is listed in Connect Customer service quotas."""

    manual_assignment_queue_configs: Optional[list[RoutingProfileManualAssignmentQueueConfig]] = Field(
        default=UNSET, alias="ManualAssignmentQueueConfigs"
    )
    """The manual assignment queues associated with the routing profile. If no queue is added, agents and supervisors
    can't pick or assign any contacts from this routing profile. The limit of 10 array members applies to the maximum
    number of RoutingProfileManualAssignmentQueueConfig objects that can be passed during a CreateRoutingProfile API
    request. It is different from the quota of 50 queues per routing profile per instance that is listed in Connect
    Customer service quotas. For voice contacts, manual assignment supports only agent-first callback contacts. Chat,
    email, and task contacts are fully s"""

    media_concurrencies: list[MediaConcurrency] = Field(alias="MediaConcurrencies")
    """The channels that agents can handle in the Contact Control Panel (CCP) for this routing profile."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    agent_availability_timer: Optional[AgentAvailabilityTimerRoutingProfilesRequestOrStr] = Field(
        default=UNSET, alias="AgentAvailabilityTimer"
    )
    """Whether agents with this routing profile will have their routing order calculated based on longest idle time or
    time since their last inbound contact."""


class RoutingProfilesRequestDict(TypedDict):
    name: str
    description: str
    default_outbound_queue_id: str
    queue_configs: NotRequired[list[RoutingProfileQueueConfigDict]]
    manual_assignment_queue_configs: NotRequired[list[RoutingProfileManualAssignmentQueueConfigDict]]
    media_concurrencies: list[MediaConcurrencyDict]
    tags: NotRequired[dict[str, str]]
    agent_availability_timer: NotRequired[AgentAvailabilityTimerRoutingProfilesRequestOrStr]
