from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScreenShare(str, Enum):
    """The screen sharing capability that is enabled for the participant. SEND indicates the participant can share their
    screen."""

    SEND = "SEND"

    __str__ = str.__str__


ScreenShareOrStr: TypeAlias = Annotated[ScreenShare | str, open_enum_validator(ScreenShare)]
