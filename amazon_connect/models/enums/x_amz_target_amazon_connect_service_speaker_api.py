from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonConnectServiceSpeakerApi(str, Enum):
    VOICE_ID_DELETE_SPEAKER = "VoiceID.DeleteSpeaker"

    __str__ = str.__str__


XAmzTargetAmazonConnectServiceSpeakerApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonConnectServiceSpeakerApi | str, open_enum_validator(XAmzTargetAmazonConnectServiceSpeakerApi)
]
