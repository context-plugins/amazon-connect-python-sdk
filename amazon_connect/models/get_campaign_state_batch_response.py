from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_campaign_state_response import FailedCampaignStateResponse, FailedCampaignStateResponseDict
from .successful_campaign_state_response import SuccessfulCampaignStateResponse, SuccessfulCampaignStateResponseDict


class GetCampaignStateBatchResponse(SdkBaseModel):
    successful_requests: Optional[list[SuccessfulCampaignStateResponse]] = Field(
        default=UNSET, alias="successfulRequests"
    )
    failed_requests: Optional[list[FailedCampaignStateResponse]] = Field(default=UNSET, alias="failedRequests")


class GetCampaignStateBatchResponseDict(TypedDict):
    successful_requests: NotRequired[list[SuccessfulCampaignStateResponseDict]]
    failed_requests: NotRequired[list[FailedCampaignStateResponseDict]]
