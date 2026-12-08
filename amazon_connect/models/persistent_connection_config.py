from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.channel_persistent_connection_config import ChannelPersistentConnectionConfigOrStr


class PersistentConnectionConfig(SdkBaseModel):
    channel: ChannelPersistentConnectionConfigOrStr = Field(alias="Channel")
    """Configuration settings for persistent connection. Only VOICE is supported for this data type."""

    persistent_connection: bool = Field(alias="PersistentConnection")
    """Indicates whether persistent connection is enabled. When enabled, the agent's connection is maintained after a
    call ends, enabling subsequent calls to connect faster."""


class PersistentConnectionConfigDict(TypedDict):
    channel: ChannelPersistentConnectionConfigOrStr
    persistent_connection: bool
