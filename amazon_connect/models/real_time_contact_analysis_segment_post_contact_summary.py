from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_code import FailureCodeOrStr
from .enums.status_real_time_contact_analysis_segment_post_contact_summary import (
    StatusRealTimeContactAnalysisSegmentPostContactSummaryOrStr,
)


class RealTimeContactAnalysisSegmentPostContactSummary(SdkBaseModel):
    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The content of the summary."""

    status: StatusRealTimeContactAnalysisSegmentPostContactSummaryOrStr = Field(alias="Status")
    """Whether the summary was successfully COMPLETED or FAILED to be generated."""

    failure_code: Optional[FailureCodeOrStr] = Field(default=UNSET, alias="FailureCode")
    """If the summary failed to be generated, one of the following failure codes occurs: QUOTA_EXCEEDED: The number of
    concurrent analytics jobs reached your service quota. INSUFFICIENT_CONVERSATION_CONTENT: The conversation needs to
    have at least one turn from both the participants in order to generate the summary. FAILED_SAFETY_GUIDELINES: The
    generated summary cannot be provided because it failed to meet system safety guidelines.
    INVALID_ANALYSIS_CONFIGURATION: This code occurs when, for example, you're using a language that isn't supported by
    generative AI-powered post-contact summaries. INTERNAL"""


class RealTimeContactAnalysisSegmentPostContactSummaryDict(TypedDict):
    content: NotRequired[str]
    status: StatusRealTimeContactAnalysisSegmentPostContactSummaryOrStr
    failure_code: NotRequired[FailureCodeOrStr]
