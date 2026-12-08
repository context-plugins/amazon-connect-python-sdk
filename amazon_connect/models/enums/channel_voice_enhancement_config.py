from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelVoiceEnhancementConfig(str, Enum):
    """The channel for this voice enhancement configuration. Only VOICE is supported for this data type."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelVoiceEnhancementConfigOrStr: TypeAlias = Annotated[
    ChannelVoiceEnhancementConfig | str, open_enum_validator(ChannelVoiceEnhancementConfig)
]
