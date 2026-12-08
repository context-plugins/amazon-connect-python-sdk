from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .real_time_contact_analysis_character_interval import (
    RealTimeContactAnalysisCharacterInterval,
    RealTimeContactAnalysisCharacterIntervalDict,
)


class RealTimeContactAnalysisTranscriptItemWithContent(SdkBaseModel):
    content: Optional[str] = Field(default=UNSET, alias="Content")
    """Part of the transcript content that contains identified issue. Can be redacted"""

    id: str = Field(alias="Id")
    """Transcript identifier. Matches the identifier from one of the TranscriptSegments."""

    character_offsets: Optional[RealTimeContactAnalysisCharacterInterval] = Field(
        default=UNSET, alias="CharacterOffsets"
    )


class RealTimeContactAnalysisTranscriptItemWithContentDict(TypedDict):
    content: NotRequired[str]
    id: str
    character_offsets: NotRequired[RealTimeContactAnalysisCharacterIntervalDict]
