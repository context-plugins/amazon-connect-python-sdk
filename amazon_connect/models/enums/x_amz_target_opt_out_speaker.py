from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetOptOutSpeaker(str, Enum):
    VOICE_ID_OPT_OUT_SPEAKER = "VoiceID.OptOutSpeaker"

    __str__ = str.__str__


XAmzTargetOptOutSpeakerOrStr: TypeAlias = Annotated[
    XAmzTargetOptOutSpeaker | str, open_enum_validator(XAmzTargetOptOutSpeaker)
]
