from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelAmazonConnectServiceContactsApi(str, Enum):
    """How the contact reached your contact center."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelAmazonConnectServiceContactsApiOrStr: TypeAlias = Annotated[
    ChannelAmazonConnectServiceContactsApi | str, open_enum_validator(ChannelAmazonConnectServiceContactsApi)
]
