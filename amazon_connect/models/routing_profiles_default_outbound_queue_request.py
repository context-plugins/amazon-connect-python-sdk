from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RoutingProfilesDefaultOutboundQueueRequest(SdkBaseModel):
    default_outbound_queue_id: str = Field(alias="DefaultOutboundQueueId")
    """The identifier for the default outbound queue."""


class RoutingProfilesDefaultOutboundQueueRequestDict(TypedDict):
    default_outbound_queue_id: str
