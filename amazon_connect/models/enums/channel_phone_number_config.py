from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelPhoneNumberConfig(str, Enum):
    """The channel for this phone number configuration. Only VOICE is supported for this data type."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelPhoneNumberConfigOrStr: TypeAlias = Annotated[
    ChannelPhoneNumberConfig | str, open_enum_validator(ChannelPhoneNumberConfig)
]
