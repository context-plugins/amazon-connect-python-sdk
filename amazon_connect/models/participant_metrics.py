from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.participant_type import ParticipantTypeOrStr


class ParticipantMetrics(SdkBaseModel):
    participant_id: Optional[str] = Field(default=UNSET, alias="ParticipantId")
    """The Participant's ID."""

    participant_type: Optional[ParticipantTypeOrStr] = Field(default=UNSET, alias="ParticipantType")
    """Information about the conversation participant. Following are the participant types: [Agent, Customer,
    Supervisor]."""

    conversation_abandon: Optional[bool] = Field(default=UNSET, alias="ConversationAbandon")
    """A boolean flag indicating whether the chat conversation was abandoned by a Participant."""

    messages_sent: Optional[int] = Field(default=UNSET, alias="MessagesSent")
    """Number of chat messages sent by Participant."""

    num_responses: Optional[int] = Field(default=UNSET, alias="NumResponses")
    """Number of chat messages sent by Participant."""

    message_length_in_chars: Optional[int] = Field(default=UNSET, alias="MessageLengthInChars")
    """Number of chat characters sent by Participant."""

    total_response_time_in_millis: Optional[int] = Field(default=UNSET, alias="TotalResponseTimeInMillis")
    """Total chat response time by Participant."""

    max_response_time_in_millis: Optional[int] = Field(default=UNSET, alias="MaxResponseTimeInMillis")
    """Maximum chat response time by Participant."""

    last_message_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastMessageTimestamp")
    """Timestamp of last chat message by Participant."""


class ParticipantMetricsDict(TypedDict):
    participant_id: NotRequired[str]
    participant_type: NotRequired[ParticipantTypeOrStr]
    conversation_abandon: NotRequired[bool]
    messages_sent: NotRequired[int]
    num_responses: NotRequired[int]
    message_length_in_chars: NotRequired[int]
    total_response_time_in_millis: NotRequired[int]
    max_response_time_in_millis: NotRequired[int]
    last_message_timestamp: NotRequired[RFC3339DateTime]
