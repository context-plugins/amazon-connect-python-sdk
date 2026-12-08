from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelAmazonConnectServiceMetricsApi(str, Enum):
    """The channel of the contact."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelAmazonConnectServiceMetricsApiOrStr: TypeAlias = Annotated[
    ChannelAmazonConnectServiceMetricsApi | str, open_enum_validator(ChannelAmazonConnectServiceMetricsApi)
]
