from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_auto_accept_config import ChannelAutoAcceptConfigOrStr


class AutoAcceptConfig(SdkBaseModel):
    channel: ChannelAutoAcceptConfigOrStr = Field(alias="Channel")
    """The channel for this auto-accept configuration. Valid values: VOICE, CHAT, TASK, EMAIL."""

    auto_accept: bool = Field(alias="AutoAccept")
    """Indicates whether auto-accept is enabled for this channel. When enabled, available agents are automatically
    connected to contacts from this channel."""

    agent_first_callback_auto_accept: Optional[bool] = Field(default=UNSET, alias="AgentFirstCallbackAutoAccept")
    """Indicates whether auto-accept is enabled for agent-first callbacks. This setting only applies to the VOICE
    channel."""


class AutoAcceptConfigDict(TypedDict):
    channel: ChannelAutoAcceptConfigOrStr
    auto_accept: bool
    agent_first_callback_auto_accept: NotRequired[bool]
