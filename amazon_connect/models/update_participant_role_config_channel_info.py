from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_participant_role_config import ChatParticipantRoleConfig, ChatParticipantRoleConfigDict


class UpdateParticipantRoleConfigChannelInfo(SdkBaseModel):
    """Exactly one member is set."""

    chat: Optional[ChatParticipantRoleConfig] = Field(default=UNSET, alias="Chat")


class UpdateParticipantRoleConfigChannelInfoDict(TypedDict):
    chat: NotRequired[ChatParticipantRoleConfigDict]
