from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelAmazonConnectServiceQueuesApi(str, Enum):
    """The channels this queue supports."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelAmazonConnectServiceQueuesApiOrStr: TypeAlias = Annotated[
    ChannelAmazonConnectServiceQueuesApi | str, open_enum_validator(ChannelAmazonConnectServiceQueuesApi)
]
