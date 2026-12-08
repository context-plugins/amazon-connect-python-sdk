from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VoiceEnhancementMode(str, Enum):
    """The voice enhancement mode."""

    VOICE_ISOLATION = "VOICE_ISOLATION"
    NOISE_SUPPRESSION = "NOISE_SUPPRESSION"
    NONE = "NONE"

    __str__ = str.__str__


VoiceEnhancementModeOrStr: TypeAlias = Annotated[VoiceEnhancementMode | str, open_enum_validator(VoiceEnhancementMode)]
