from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.agent_availability_timer import AgentAvailabilityTimerOrStr
from .media_concurrency import MediaConcurrency, MediaConcurrencyDict


class RoutingProfile(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the routing profile."""

    routing_profile_arn: Optional[str] = Field(default=UNSET, alias="RoutingProfileArn")
    """The Amazon Resource Name (ARN) of the routing profile."""

    routing_profile_id: Optional[str] = Field(default=UNSET, alias="RoutingProfileId")
    """The identifier of the routing profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the routing profile."""

    media_concurrencies: Optional[list[MediaConcurrency]] = Field(default=UNSET, alias="MediaConcurrencies")
    """The channels agents can handle in the Contact Control Panel (CCP) for this routing profile."""

    default_outbound_queue_id: Optional[str] = Field(default=UNSET, alias="DefaultOutboundQueueId")
    """The identifier of the default outbound queue for this routing profile."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    number_of_associated_queues: Optional[int] = Field(default=UNSET, alias="NumberOfAssociatedQueues")
    """The number of associated queues in routing profile."""

    number_of_associated_manual_assignment_queues: Optional[int] = Field(
        default=UNSET, alias="NumberOfAssociatedManualAssignmentQueues"
    )
    """The number of associated manual assignment queues in routing profile."""

    number_of_associated_users: Optional[int] = Field(default=UNSET, alias="NumberOfAssociatedUsers")
    """The number of associated users in routing profile."""

    agent_availability_timer: Optional[AgentAvailabilityTimerOrStr] = Field(
        default=UNSET, alias="AgentAvailabilityTimer"
    )
    """Whether agents with this routing profile will have their routing order calculated based on time since their last
    inbound contact or longest idle time."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Whether this a default routing profile."""

    associated_queue_ids: Optional[list[str]] = Field(default=UNSET, alias="AssociatedQueueIds")
    """The IDs of the associated queue."""

    associated_manual_assignment_queue_ids: Optional[list[str]] = Field(
        default=UNSET, alias="AssociatedManualAssignmentQueueIds"
    )
    """The IDs of the associated manual assignment queues."""


class RoutingProfileDict(TypedDict):
    instance_id: NotRequired[str]
    name: NotRequired[str]
    routing_profile_arn: NotRequired[str]
    routing_profile_id: NotRequired[str]
    description: NotRequired[str]
    media_concurrencies: NotRequired[list[MediaConcurrencyDict]]
    default_outbound_queue_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    number_of_associated_queues: NotRequired[int]
    number_of_associated_manual_assignment_queues: NotRequired[int]
    number_of_associated_users: NotRequired[int]
    agent_availability_timer: NotRequired[AgentAvailabilityTimerOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    is_default: NotRequired[bool]
    associated_queue_ids: NotRequired[list[str]]
    associated_manual_assignment_queue_ids: NotRequired[list[str]]
