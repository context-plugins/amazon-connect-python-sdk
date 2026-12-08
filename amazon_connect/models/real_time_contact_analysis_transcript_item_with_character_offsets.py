from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .real_time_contact_analysis_character_interval import (
    RealTimeContactAnalysisCharacterInterval,
    RealTimeContactAnalysisCharacterIntervalDict,
)


class RealTimeContactAnalysisTranscriptItemWithCharacterOffsets(SdkBaseModel):
    id: str = Field(alias="Id")
    """Transcript identifier. Matches the identifier from one of the TranscriptSegments."""

    character_offsets: Optional[RealTimeContactAnalysisCharacterInterval] = Field(
        default=UNSET, alias="CharacterOffsets"
    )


class RealTimeContactAnalysisTranscriptItemWithCharacterOffsetsDict(TypedDict):
    id: str
    character_offsets: NotRequired[RealTimeContactAnalysisCharacterIntervalDict]
