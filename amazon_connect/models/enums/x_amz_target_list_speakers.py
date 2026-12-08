from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSpeakers(str, Enum):
    VOICE_ID_LIST_SPEAKERS = "VoiceID.ListSpeakers"

    __str__ = str.__str__


XAmzTargetListSpeakersOrStr: TypeAlias = Annotated[
    XAmzTargetListSpeakers | str, open_enum_validator(XAmzTargetListSpeakers)
]
