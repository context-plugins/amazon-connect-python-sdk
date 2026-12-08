from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ChatContactMetrics(SdkBaseModel):
    multi_party: Optional[bool] = Field(default=UNSET, alias="MultiParty")
    """A boolean flag indicating whether multiparty chat or supervisor barge were enabled on this contact."""

    total_messages: Optional[int] = Field(default=UNSET, alias="TotalMessages")
    """The number of chat messages on the contact."""

    total_bot_messages: Optional[int] = Field(default=UNSET, alias="TotalBotMessages")
    """The total number of bot and automated messages on a chat contact."""

    total_bot_message_length_in_chars: Optional[int] = Field(default=UNSET, alias="TotalBotMessageLengthInChars")
    """The total number of characters from bot and automated messages on a chat contact."""

    conversation_close_time_in_millis: Optional[int] = Field(default=UNSET, alias="ConversationCloseTimeInMillis")
    """The time it took for a contact to end after the last customer message."""

    conversation_turn_count: Optional[int] = Field(default=UNSET, alias="ConversationTurnCount")
    """The number of conversation turns in a chat contact, which represents the back-and-forth exchanges between
    customer and other participants."""

    agent_first_response_timestamp: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="AgentFirstResponseTimestamp"
    )
    """The agent first response timestamp for a chat contact."""

    agent_first_response_time_in_millis: Optional[int] = Field(default=UNSET, alias="AgentFirstResponseTimeInMillis")
    """The time for an agent to respond after obtaining a chat contact."""


class ChatContactMetricsDict(TypedDict):
    multi_party: NotRequired[bool]
    total_messages: NotRequired[int]
    total_bot_messages: NotRequired[int]
    total_bot_message_length_in_chars: NotRequired[int]
    conversation_close_time_in_millis: NotRequired[int]
    conversation_turn_count: NotRequired[int]
    agent_first_response_timestamp: NotRequired[RFC3339DateTime]
    agent_first_response_time_in_millis: NotRequired[int]
