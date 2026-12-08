from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.match_type import MatchTypeOrStr
from .enums.participant_role_transcript_criteria import ParticipantRoleTranscriptCriteriaOrStr


class TranscriptCriteria(SdkBaseModel):
    participant_role: ParticipantRoleTranscriptCriteriaOrStr = Field(alias="ParticipantRole")
    """The participant role in a transcript"""

    search_text: list[str] = Field(alias="SearchText")
    """The words or phrases used to search within a transcript."""

    match_type: MatchTypeOrStr = Field(alias="MatchType")
    """The match type combining search criteria using multiple search texts in a transcript criteria."""


class TranscriptCriteriaDict(TypedDict):
    participant_role: ParticipantRoleTranscriptCriteriaOrStr
    search_text: list[str]
    match_type: MatchTypeOrStr
