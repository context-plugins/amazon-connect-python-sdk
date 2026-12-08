from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VoiceEnhancementModeAmazonConnectServiceContactsApi(str, Enum):
    """The voice enhancement mode used by the agent as the call is ending. Valid values: VOICE_ISOLATION |
    NOISE_SUPPRESSION | NONE. A value of null indicates this mode has not yet been set for this user."""

    VOICE_ISOLATION = "VOICE_ISOLATION"
    NOISE_SUPPRESSION = "NOISE_SUPPRESSION"
    NONE = "NONE"

    __str__ = str.__str__


VoiceEnhancementModeAmazonConnectServiceContactsApiOrStr: TypeAlias = Annotated[
    VoiceEnhancementModeAmazonConnectServiceContactsApi | str,
    open_enum_validator(VoiceEnhancementModeAmazonConnectServiceContactsApi),
]
