from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .outbound_request import OutboundRequest, OutboundRequestDict


class V2CampaignsOutboundRequestsRequest(SdkBaseModel):
    outbound_requests: list[OutboundRequest] = Field(alias="outboundRequests")


class V2CampaignsOutboundRequestsRequestDict(TypedDict):
    outbound_requests: list[OutboundRequestDict]
