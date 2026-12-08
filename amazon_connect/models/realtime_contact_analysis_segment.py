from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .real_time_contact_analysis_segment_attachments import (
    RealTimeContactAnalysisSegmentAttachments,
    RealTimeContactAnalysisSegmentAttachmentsDict,
)
from .real_time_contact_analysis_segment_categories import (
    RealTimeContactAnalysisSegmentCategories,
    RealTimeContactAnalysisSegmentCategoriesDict,
)
from .real_time_contact_analysis_segment_event import (
    RealTimeContactAnalysisSegmentEvent,
    RealTimeContactAnalysisSegmentEventDict,
)
from .real_time_contact_analysis_segment_extracted_information import (
    RealTimeContactAnalysisSegmentExtractedInformation,
    RealTimeContactAnalysisSegmentExtractedInformationDict,
)
from .real_time_contact_analysis_segment_issues import (
    RealTimeContactAnalysisSegmentIssues,
    RealTimeContactAnalysisSegmentIssuesDict,
)
from .real_time_contact_analysis_segment_post_contact_summary import (
    RealTimeContactAnalysisSegmentPostContactSummary,
    RealTimeContactAnalysisSegmentPostContactSummaryDict,
)
from .real_time_contact_analysis_segment_transcript import (
    RealTimeContactAnalysisSegmentTranscript,
    RealTimeContactAnalysisSegmentTranscriptDict,
)


class RealtimeContactAnalysisSegment(SdkBaseModel):
    """Exactly one member is set."""

    transcript: Optional[RealTimeContactAnalysisSegmentTranscript] = Field(default=UNSET, alias="Transcript")
    categories: Optional[RealTimeContactAnalysisSegmentCategories] = Field(default=UNSET, alias="Categories")
    issues: Optional[RealTimeContactAnalysisSegmentIssues] = Field(default=UNSET, alias="Issues")
    event: Optional[RealTimeContactAnalysisSegmentEvent] = Field(default=UNSET, alias="Event")
    attachments: Optional[RealTimeContactAnalysisSegmentAttachments] = Field(default=UNSET, alias="Attachments")
    post_contact_summary: Optional[RealTimeContactAnalysisSegmentPostContactSummary] = Field(
        default=UNSET, alias="PostContactSummary"
    )
    extracted_information: Optional[RealTimeContactAnalysisSegmentExtractedInformation] = Field(
        default=UNSET, alias="ExtractedInformation"
    )


class RealtimeContactAnalysisSegmentDict(TypedDict):
    transcript: NotRequired[RealTimeContactAnalysisSegmentTranscriptDict]
    categories: NotRequired[RealTimeContactAnalysisSegmentCategoriesDict]
    issues: NotRequired[RealTimeContactAnalysisSegmentIssuesDict]
    event: NotRequired[RealTimeContactAnalysisSegmentEventDict]
    attachments: NotRequired[RealTimeContactAnalysisSegmentAttachmentsDict]
    post_contact_summary: NotRequired[RealTimeContactAnalysisSegmentPostContactSummaryDict]
    extracted_information: NotRequired[RealTimeContactAnalysisSegmentExtractedInformationDict]
