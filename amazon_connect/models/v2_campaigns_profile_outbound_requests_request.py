from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .profile_outbound_request import ProfileOutboundRequest, ProfileOutboundRequestDict


class V2CampaignsProfileOutboundRequestsRequest(SdkBaseModel):
    profile_outbound_requests: list[ProfileOutboundRequest] = Field(alias="profileOutboundRequests")


class V2CampaignsProfileOutboundRequestsRequestDict(TypedDict):
    profile_outbound_requests: list[ProfileOutboundRequestDict]
