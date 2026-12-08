from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ai_agent_input import AiAgentInput, AiAgentInputDict
from .chat_message import ChatMessage, ChatMessageDict
from .participant_details import ParticipantDetails, ParticipantDetailsDict
from .persistent_chat import PersistentChat, PersistentChatDict


class ContactAssistantRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    ai_agent: AiAgentInput = Field(alias="AiAgent")
    participant_details: ParticipantDetails = Field(alias="ParticipantDetails")
    initial_message: Optional[ChatMessage] = Field(default=UNSET, alias="InitialMessage")
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A map of key-value pairs to associate with the contact. We make these attributes available to flows as standard
    contact attributes. You can provide up to 32,768 UTF-8 bytes across all key-value pairs for each contact."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    persistent_chat: Optional[PersistentChat] = Field(default=UNSET, alias="PersistentChat")
    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The identifier of an Connect Customer contact related to the new assistant contact. You cannot provide both
    RelatedContactId and PersistentChat."""


class ContactAssistantRequestDict(TypedDict):
    instance_id: str
    ai_agent: AiAgentInputDict
    participant_details: ParticipantDetailsDict
    initial_message: NotRequired[ChatMessageDict]
    attributes: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    persistent_chat: NotRequired[PersistentChatDict]
    related_contact_id: NotRequired[str]
