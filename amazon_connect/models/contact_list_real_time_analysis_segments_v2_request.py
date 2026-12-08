from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_type import OutputTypeOrStr
from .enums.segment_type import SegmentTypeOrStr
from .real_time_contact_analysis_segments_filter import (
    RealTimeContactAnalysisSegmentsFilter,
    RealTimeContactAnalysisSegmentsFilterDict,
)


class ContactListRealTimeAnalysisSegmentsV2Request(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    output_type: OutputTypeOrStr = Field(alias="OutputType")
    """The Contact Lens output type to be returned."""

    segment_types: list[SegmentTypeOrStr] = Field(alias="SegmentTypes")
    """Enum with segment types . Each value corresponds to a segment type returned in the segments list of the API. Each
    segment type has its own structure. Different channels may have different sets of supported segment types."""

    list_filter: Optional[RealTimeContactAnalysisSegmentsFilter] = Field(default=UNSET, alias="ListFilter")


class ContactListRealTimeAnalysisSegmentsV2RequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    output_type: OutputTypeOrStr
    segment_types: list[SegmentTypeOrStr]
    list_filter: NotRequired[RealTimeContactAnalysisSegmentsFilterDict]
