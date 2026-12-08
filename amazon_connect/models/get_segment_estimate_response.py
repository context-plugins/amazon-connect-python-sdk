from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_get_segment_estimate_response import StatusGetSegmentEstimateResponseOrStr


class GetSegmentEstimateResponse(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The unique name of the domain."""

    estimate_id: Optional[str] = Field(default=UNSET, alias="EstimateId")
    """The QueryId which is the same as the value passed in QueryId."""

    status: Optional[StatusGetSegmentEstimateResponseOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the query."""

    estimate: Optional[str] = Field(default=UNSET, alias="Estimate")
    """The estimated number of profiles contained in the segment."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message if there is any error."""

    status_code: Optional[int] = Field(default=UNSET, alias="StatusCode")
    """The status code of the segment estimate."""


class GetSegmentEstimateResponseDict(TypedDict):
    domain_name: NotRequired[str]
    estimate_id: NotRequired[str]
    status: NotRequired[StatusGetSegmentEstimateResponseOrStr]
    estimate: NotRequired[str]
    message: NotRequired[str]
    status_code: NotRequired[int]
