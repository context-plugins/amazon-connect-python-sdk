from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .real_time_contact_analysis_segments_filter import (
    RealTimeContactAnalysisSegmentsFilter,
    RealTimeContactAnalysisSegmentsFilterDict,
)


class RealtimeContactAnalysisAnalysisSegmentsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Amazon Connect instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    list_filter: Optional[RealTimeContactAnalysisSegmentsFilter] = Field(default=UNSET, alias="ListFilter")


class RealtimeContactAnalysisAnalysisSegmentsRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    list_filter: NotRequired[RealTimeContactAnalysisSegmentsFilterDict]
