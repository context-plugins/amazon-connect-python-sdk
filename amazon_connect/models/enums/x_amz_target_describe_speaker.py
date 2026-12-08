from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSpeaker(str, Enum):
    VOICE_ID_DESCRIBE_SPEAKER = "VoiceID.DescribeSpeaker"

    __str__ = str.__str__


XAmzTargetDescribeSpeakerOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSpeaker | str, open_enum_validator(XAmzTargetDescribeSpeaker)
]
