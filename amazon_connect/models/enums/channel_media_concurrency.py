from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelMediaConcurrency(str, Enum):
    """The channels that agents can handle in the Contact Control Panel (CCP)."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelMediaConcurrencyOrStr: TypeAlias = Annotated[
    ChannelMediaConcurrency | str, open_enum_validator(ChannelMediaConcurrency)
]
