from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Video(str, Enum):
    """The configuration having the video and screen sharing capabilities for participants over the call."""

    SEND = "SEND"

    __str__ = str.__str__


VideoOrStr: TypeAlias = Annotated[Video | str, open_enum_validator(Video)]
