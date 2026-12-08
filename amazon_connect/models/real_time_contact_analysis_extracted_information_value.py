from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .real_time_contact_analysis_transcript_item_with_character_offsets import (
    RealTimeContactAnalysisTranscriptItemWithCharacterOffsets,
    RealTimeContactAnalysisTranscriptItemWithCharacterOffsetsDict,
)


class RealTimeContactAnalysisExtractedInformationValue(SdkBaseModel):
    content: str = Field(alias="Content")
    """The text content of the extracted value."""

    points_of_interest: list[RealTimeContactAnalysisTranscriptItemWithCharacterOffsets] = Field(
        alias="PointsOfInterest"
    )
    """The sections in the conversation that indicate where the extracted value was found."""


class RealTimeContactAnalysisExtractedInformationValueDict(TypedDict):
    content: str
    points_of_interest: list[RealTimeContactAnalysisTranscriptItemWithCharacterOffsetsDict]
