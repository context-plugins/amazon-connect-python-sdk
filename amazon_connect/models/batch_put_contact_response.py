from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_request import FailedRequest, FailedRequestDict
from .successful_request import SuccessfulRequest, SuccessfulRequestDict


class BatchPutContactResponse(SdkBaseModel):
    successful_request_list: Optional[list[SuccessfulRequest]] = Field(default=UNSET, alias="SuccessfulRequestList")
    """List of requests for which contact was successfully created."""

    failed_request_list: Optional[list[FailedRequest]] = Field(default=UNSET, alias="FailedRequestList")
    """List of requests for which contact creation failed."""


class BatchPutContactResponseDict(TypedDict):
    successful_request_list: NotRequired[list[SuccessfulRequestDict]]
    failed_request_list: NotRequired[list[FailedRequestDict]]
