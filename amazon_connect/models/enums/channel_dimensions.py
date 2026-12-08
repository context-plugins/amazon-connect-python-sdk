from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelDimensions(str, Enum):
    """The channel used for grouping and filters."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelDimensionsOrStr: TypeAlias = Annotated[ChannelDimensions | str, open_enum_validator(ChannelDimensions)]
