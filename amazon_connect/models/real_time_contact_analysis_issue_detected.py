from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .real_time_contact_analysis_transcript_item_with_content import (
    RealTimeContactAnalysisTranscriptItemWithContent,
    RealTimeContactAnalysisTranscriptItemWithContentDict,
)


class RealTimeContactAnalysisIssueDetected(SdkBaseModel):
    transcript_items: list[RealTimeContactAnalysisTranscriptItemWithContent] = Field(alias="TranscriptItems")
    """List of the transcript items (segments) that are associated with a given issue."""


class RealTimeContactAnalysisIssueDetectedDict(TypedDict):
    transcript_items: list[RealTimeContactAnalysisTranscriptItemWithContentDict]
