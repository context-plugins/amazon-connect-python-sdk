from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendChatIntegrationEventResponse(SdkBaseModel):
    initial_contact_id: Optional[str] = Field(default=UNSET, alias="InitialContactId")
    """Identifier of chat contact used to handle integration event. This may be null if the integration event is not
    valid without an already existing chat contact."""

    new_chat_created: Optional[bool] = Field(default=UNSET, alias="NewChatCreated")
    """Whether handling the integration event resulted in creating a new chat or acting on existing chat."""


class SendChatIntegrationEventResponseDict(TypedDict):
    initial_contact_id: NotRequired[str]
    new_chat_created: NotRequired[bool]
