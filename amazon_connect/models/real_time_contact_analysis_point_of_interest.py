from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .real_time_contact_analysis_transcript_item_with_character_offsets import (
    RealTimeContactAnalysisTranscriptItemWithCharacterOffsets,
    RealTimeContactAnalysisTranscriptItemWithCharacterOffsetsDict,
)


class RealTimeContactAnalysisPointOfInterest(SdkBaseModel):
    transcript_items: Optional[list[RealTimeContactAnalysisTranscriptItemWithCharacterOffsets]] = Field(
        default=UNSET, alias="TranscriptItems"
    )
    """List of the transcript items (segments) that are associated with a given point of interest."""


class RealTimeContactAnalysisPointOfInterestDict(TypedDict):
    transcript_items: NotRequired[list[RealTimeContactAnalysisTranscriptItemWithCharacterOffsetsDict]]
