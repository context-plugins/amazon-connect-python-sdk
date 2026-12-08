from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .campaign_summary import CampaignSummary, CampaignSummaryDict


class ListCampaignsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    campaign_summary_list: Optional[list[CampaignSummary]] = Field(default=UNSET, alias="campaignSummaryList")


class ListCampaignsResponseDict(TypedDict):
    next_token: NotRequired[str]
    campaign_summary_list: NotRequired[list[CampaignSummaryDict]]
