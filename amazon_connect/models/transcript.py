from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_type_transcript import MatchTypeTranscriptOrStr
from .transcript_criteria import TranscriptCriteria, TranscriptCriteriaDict


class Transcript(SdkBaseModel):
    criteria: list[TranscriptCriteria] = Field(alias="Criteria")
    """The list of search criteria based on Contact Lens conversational analytics transcript."""

    match_type: Optional[MatchTypeTranscriptOrStr] = Field(default=UNSET, alias="MatchType")
    """The match type combining search criteria using multiple transcript criteria."""


class TranscriptDict(TypedDict):
    criteria: list[TranscriptCriteriaDict]
    match_type: NotRequired[MatchTypeTranscriptOrStr]
