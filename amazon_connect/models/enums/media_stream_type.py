from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MediaStreamType(str, Enum):
    """Information about the media stream used during the conversation."""

    AUDIO = "AUDIO"
    VIDEO = "VIDEO"

    __str__ = str.__str__


MediaStreamTypeOrStr: TypeAlias = Annotated[MediaStreamType | str, open_enum_validator(MediaStreamType)]
