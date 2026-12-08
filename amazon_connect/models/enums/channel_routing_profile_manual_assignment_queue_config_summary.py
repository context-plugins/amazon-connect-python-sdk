from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelRoutingProfileManualAssignmentQueueConfigSummary(str, Enum):
    """The channels this queue supports. Valid Values: CHAT | TASK | EMAIL VOICE is not supported. The information shown
    below is incorrect. We're working to correct it."""

    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelRoutingProfileManualAssignmentQueueConfigSummaryOrStr: TypeAlias = Annotated[
    ChannelRoutingProfileManualAssignmentQueueConfigSummary | str,
    open_enum_validator(ChannelRoutingProfileManualAssignmentQueueConfigSummary),
]
