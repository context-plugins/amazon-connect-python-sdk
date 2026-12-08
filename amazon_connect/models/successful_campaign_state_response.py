from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulCampaignStateResponse(SdkBaseModel):
    campaign_id: Optional[str] = Field(default=UNSET, alias="campaignId")
    state: Optional[str] = UNSET


class SuccessfulCampaignStateResponseDict(TypedDict):
    campaign_id: NotRequired[str]
    state: NotRequired[str]
