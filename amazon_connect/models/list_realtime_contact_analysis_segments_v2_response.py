from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_list_realtime_contact_analysis_segments_v2_response import (
    ChannelListRealtimeContactAnalysisSegmentsV2ResponseOrStr,
)
from .enums.status_list_realtime_contact_analysis_segments_v2_response import (
    StatusListRealtimeContactAnalysisSegmentsV2ResponseOrStr,
)
from .realtime_contact_analysis_segment import RealtimeContactAnalysisSegment, RealtimeContactAnalysisSegmentDict


class ListRealtimeContactAnalysisSegmentsV2Response(SdkBaseModel):
    channel: ChannelListRealtimeContactAnalysisSegmentsV2ResponseOrStr = Field(alias="Channel")
    """The channel of the contact. Only CHAT is supported. This API does not support VOICE. If you attempt to use it for
    the VOICE channel, an InvalidRequestException error occurs."""

    status: StatusListRealtimeContactAnalysisSegmentsV2ResponseOrStr = Field(alias="Status")
    """Status of real-time contact analysis."""

    segments: list[RealtimeContactAnalysisSegment] = Field(alias="Segments")
    """An analyzed transcript or category."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListRealtimeContactAnalysisSegmentsV2ResponseDict(TypedDict):
    channel: ChannelListRealtimeContactAnalysisSegmentsV2ResponseOrStr
    status: StatusListRealtimeContactAnalysisSegmentsV2ResponseOrStr
    segments: list[RealtimeContactAnalysisSegmentDict]
    next_token: NotRequired[str]
