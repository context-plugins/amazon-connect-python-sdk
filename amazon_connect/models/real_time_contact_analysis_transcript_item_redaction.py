from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .real_time_contact_analysis_character_interval import (
    RealTimeContactAnalysisCharacterInterval,
    RealTimeContactAnalysisCharacterIntervalDict,
)


class RealTimeContactAnalysisTranscriptItemRedaction(SdkBaseModel):
    character_offsets: Optional[list[RealTimeContactAnalysisCharacterInterval]] = Field(
        default=UNSET, alias="CharacterOffsets"
    )
    """List of character intervals each describing a part of the text that was redacted. For OutputType.Raw, part of the
    original text that contains data that can be redacted. For OutputType.Redacted, part of the string with redaction
    tag."""


class RealTimeContactAnalysisTranscriptItemRedactionDict(TypedDict):
    character_offsets: NotRequired[list[RealTimeContactAnalysisCharacterIntervalDict]]
