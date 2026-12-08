from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartAssistantContactResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact within the Connect Customer instance."""

    participant_id: Optional[str] = Field(default=UNSET, alias="ParticipantId")
    """The identifier of the chat participant. The participant identifier remains the same throughout the chat
    lifecycle."""

    participant_token: Optional[str] = Field(default=UNSET, alias="ParticipantToken")
    """The token that the chat participant uses with the CreateParticipantConnection operation. The token remains valid
    for the lifetime of the chat participant."""

    continued_from_contact_id: Optional[str] = Field(default=UNSET, alias="ContinuedFromContactId")
    """The identifier of the contact from which the chat continues, returned only for persistent chats."""


class StartAssistantContactResponseDict(TypedDict):
    contact_id: NotRequired[str]
    participant_id: NotRequired[str]
    participant_token: NotRequired[str]
    continued_from_contact_id: NotRequired[str]
