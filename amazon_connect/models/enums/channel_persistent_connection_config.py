from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelPersistentConnectionConfig(str, Enum):
    """Configuration settings for persistent connection. Only VOICE is supported for this data type."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelPersistentConnectionConfigOrStr: TypeAlias = Annotated[
    ChannelPersistentConnectionConfig | str, open_enum_validator(ChannelPersistentConnectionConfig)
]
