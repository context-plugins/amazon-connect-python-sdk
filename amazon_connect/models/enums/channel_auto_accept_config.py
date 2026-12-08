from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelAutoAcceptConfig(str, Enum):
    """The channel for this auto-accept configuration. Valid values: VOICE, CHAT, TASK, EMAIL."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelAutoAcceptConfigOrStr: TypeAlias = Annotated[
    ChannelAutoAcceptConfig | str, open_enum_validator(ChannelAutoAcceptConfig)
]
