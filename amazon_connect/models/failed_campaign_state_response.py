from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedCampaignStateResponse(SdkBaseModel):
    campaign_id: Optional[str] = Field(default=UNSET, alias="campaignId")
    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")


class FailedCampaignStateResponseDict(TypedDict):
    campaign_id: NotRequired[str]
    failure_code: NotRequired[str]
