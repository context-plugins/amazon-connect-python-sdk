from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .routing_profile_queue_config import RoutingProfileQueueConfig, RoutingProfileQueueConfigDict


class RoutingProfilesQueuesRequest(SdkBaseModel):
    queue_configs: list[RoutingProfileQueueConfig] = Field(alias="QueueConfigs")
    """The queues to be updated for this routing profile. Queues must first be associated to the routing profile. You
    can do this using AssociateRoutingProfileQueues."""


class RoutingProfilesQueuesRequestDict(TypedDict):
    queue_configs: list[RoutingProfileQueueConfigDict]
