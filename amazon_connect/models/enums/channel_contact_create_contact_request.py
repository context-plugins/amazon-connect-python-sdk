from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelContactCreateContactRequest(str, Enum):
    """The channel for the contact. The CHAT channel is not supported. The following information is incorrect. We're
    working to correct it."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelContactCreateContactRequestOrStr: TypeAlias = Annotated[
    ChannelContactCreateContactRequest | str, open_enum_validator(ChannelContactCreateContactRequest)
]
