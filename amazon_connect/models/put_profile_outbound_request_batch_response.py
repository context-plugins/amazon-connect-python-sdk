from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_profile_outbound_request import FailedProfileOutboundRequest, FailedProfileOutboundRequestDict
from .successful_profile_outbound_request import SuccessfulProfileOutboundRequest, SuccessfulProfileOutboundRequestDict


class PutProfileOutboundRequestBatchResponse(SdkBaseModel):
    successful_requests: Optional[list[SuccessfulProfileOutboundRequest]] = Field(
        default=UNSET, alias="successfulRequests"
    )
    failed_requests: Optional[list[FailedProfileOutboundRequest]] = Field(default=UNSET, alias="failedRequests")


class PutProfileOutboundRequestBatchResponseDict(TypedDict):
    successful_requests: NotRequired[list[SuccessfulProfileOutboundRequestDict]]
    failed_requests: NotRequired[list[FailedProfileOutboundRequestDict]]
