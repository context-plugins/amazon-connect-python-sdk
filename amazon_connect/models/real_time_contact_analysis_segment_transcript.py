from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.participant_role_system import ParticipantRoleSystemOrStr
from .enums.sentiment import SentimentOrStr
from .real_time_contact_analysis_time_data import RealTimeContactAnalysisTimeData, RealTimeContactAnalysisTimeDataDict
from .real_time_contact_analysis_transcript_item_redaction import (
    RealTimeContactAnalysisTranscriptItemRedaction,
    RealTimeContactAnalysisTranscriptItemRedactionDict,
)


class RealTimeContactAnalysisSegmentTranscript(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the transcript."""

    participant_id: str = Field(alias="ParticipantId")
    """The identifier of the participant."""

    participant_role: ParticipantRoleSystemOrStr = Field(alias="ParticipantRole")
    """The role of the participant. For example, is it a customer, agent, or system."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the participant."""

    content: str = Field(alias="Content")
    """The content of the transcript. Can be redacted."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The type of content of the item. For example, text/plain."""

    time: RealTimeContactAnalysisTimeData = Field(alias="Time")
    """Exactly one member is set."""

    redaction: Optional[RealTimeContactAnalysisTranscriptItemRedaction] = Field(default=UNSET, alias="Redaction")
    sentiment: Optional[SentimentOrStr] = Field(default=UNSET, alias="Sentiment")
    """The sentiment detected for this piece of transcript."""


class RealTimeContactAnalysisSegmentTranscriptDict(TypedDict):
    id: str
    participant_id: str
    participant_role: ParticipantRoleSystemOrStr
    display_name: NotRequired[str]
    content: str
    content_type: NotRequired[str]
    time: RealTimeContactAnalysisTimeDataDict
    redaction: NotRequired[RealTimeContactAnalysisTranscriptItemRedactionDict]
    sentiment: NotRequired[SentimentOrStr]
