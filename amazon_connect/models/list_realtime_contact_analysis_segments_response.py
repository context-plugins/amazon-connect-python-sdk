from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_lens_realtime_contact_analysis_segment import (
    ContactLensRealtimeContactAnalysisSegment,
    ContactLensRealtimeContactAnalysisSegmentDict,
)


class ListRealtimeContactAnalysisSegmentsResponse(SdkBaseModel):
    segments: list[ContactLensRealtimeContactAnalysisSegment] = Field(alias="Segments")
    """An analyzed transcript or category."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results. If response includes nextToken
    there are two possible scenarios: There are more segments so another call is required to get them. There are no more
    segments at this time, but more may be available later (real-time analysis is in progress) so the client should call
    the operation again to get new segments. If response does not include nextToken, the analysis is completed
    (successfully or failed) and there are no more segments to retrieve."""


class ListRealtimeContactAnalysisSegmentsResponseDict(TypedDict):
    segments: list[ContactLensRealtimeContactAnalysisSegmentDict]
    next_token: NotRequired[str]
