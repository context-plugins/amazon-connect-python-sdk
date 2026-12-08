from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.channel_voice_enhancement_config import ChannelVoiceEnhancementConfigOrStr
from .enums.voice_enhancement_mode import VoiceEnhancementModeOrStr


class VoiceEnhancementConfig(SdkBaseModel):
    channel: ChannelVoiceEnhancementConfigOrStr = Field(alias="Channel")
    """The channel for this voice enhancement configuration. Only VOICE is supported for this data type."""

    voice_enhancement_mode: VoiceEnhancementModeOrStr = Field(alias="VoiceEnhancementMode")
    """The voice enhancement mode."""


class VoiceEnhancementConfigDict(TypedDict):
    channel: ChannelVoiceEnhancementConfigOrStr
    voice_enhancement_mode: VoiceEnhancementModeOrStr
