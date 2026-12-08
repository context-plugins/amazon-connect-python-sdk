from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelRoutingProfileQueueReference(str, Enum):
    """The channels agents can handle in the Contact Control Panel (CCP) for this routing profile."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelRoutingProfileQueueReferenceOrStr: TypeAlias = Annotated[
    ChannelRoutingProfileQueueReference | str, open_enum_validator(ChannelRoutingProfileQueueReference)
]
