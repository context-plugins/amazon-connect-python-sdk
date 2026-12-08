from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rehydration_type import RehydrationTypeOrStr


class PersistentChat(SdkBaseModel):
    rehydration_type: Optional[RehydrationTypeOrStr] = Field(default=UNSET, alias="RehydrationType")
    """The contactId that is used for rehydration depends on the rehydration type. RehydrationType is required for
    persistent chat. ENTIRE_PAST_SESSION: Rehydrates a chat from the most recently terminated past chat contact of the
    specified past ended chat session. To use this type, provide the initialContactId of the past ended chat session in
    the sourceContactId field. In this type, Connect Customer determines the most recent chat contact on the specified
    chat session that has ended, and uses it to start a persistent chat. FROM_SEGMENT: Rehydrates a chat from the past
    chat contact that is specified"""

    source_contact_id: Optional[str] = Field(default=UNSET, alias="SourceContactId")
    """The contactId from which a persistent chat session must be started."""


class PersistentChatDict(TypedDict):
    rehydration_type: NotRequired[RehydrationTypeOrStr]
    source_contact_id: NotRequired[str]
