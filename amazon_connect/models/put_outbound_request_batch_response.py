from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_campaigns_failed_request import ConnectCampaignsFailedRequest, ConnectCampaignsFailedRequestDict
from .connect_campaigns_successful_request import (
    ConnectCampaignsSuccessfulRequest,
    ConnectCampaignsSuccessfulRequestDict,
)


class PutOutboundRequestBatchResponse(SdkBaseModel):
    successful_requests: Optional[list[ConnectCampaignsSuccessfulRequest]] = Field(
        default=UNSET, alias="successfulRequests"
    )
    failed_requests: Optional[list[ConnectCampaignsFailedRequest]] = Field(default=UNSET, alias="failedRequests")


class PutOutboundRequestBatchResponseDict(TypedDict):
    successful_requests: NotRequired[list[ConnectCampaignsSuccessfulRequestDict]]
    failed_requests: NotRequired[list[ConnectCampaignsFailedRequestDict]]
