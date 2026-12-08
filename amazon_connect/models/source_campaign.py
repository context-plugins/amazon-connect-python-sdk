from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceCampaign(SdkBaseModel):
    campaign_id: Optional[str] = Field(default=UNSET, alias="CampaignId")
    """A unique identifier for a campaign."""

    outbound_request_id: Optional[str] = Field(default=UNSET, alias="OutboundRequestId")
    """A unique identifier for a each request part of same campaign."""


class SourceCampaignDict(TypedDict):
    campaign_id: NotRequired[str]
    outbound_request_id: NotRequired[str]
