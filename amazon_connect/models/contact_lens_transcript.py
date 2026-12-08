from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sentiment import SentimentOrStr
from .issue_detected import IssueDetected, IssueDetectedDict


class ContactLensTranscript(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the transcript."""

    participant_id: str = Field(alias="ParticipantId")
    """The identifier of the participant. Valid values are CUSTOMER or AGENT."""

    participant_role: str = Field(alias="ParticipantRole")
    """The role of participant. For example, is it a customer, agent, or system."""

    content: str = Field(alias="Content")
    """The content of the transcript."""

    begin_offset_millis: int = Field(alias="BeginOffsetMillis")
    """The beginning offset in the contact for this transcript."""

    end_offset_millis: int = Field(alias="EndOffsetMillis")
    """The end offset in the contact for this transcript."""

    sentiment: Optional[SentimentOrStr] = Field(default=UNSET, alias="Sentiment")
    """The sentiment detected for this piece of transcript."""

    issues_detected: Optional[list[IssueDetected]] = Field(default=UNSET, alias="IssuesDetected")
    """List of positions where issues were detected on the transcript."""


class ContactLensTranscriptDict(TypedDict):
    id: str
    participant_id: str
    participant_role: str
    content: str
    begin_offset_millis: int
    end_offset_millis: int
    sentiment: NotRequired[SentimentOrStr]
    issues_detected: NotRequired[list[IssueDetectedDict]]
