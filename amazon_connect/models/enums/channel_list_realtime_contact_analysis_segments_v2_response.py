from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelListRealtimeContactAnalysisSegmentsV2Response(str, Enum):
    """The channel of the contact. Only CHAT is supported. This API does not support VOICE. If you attempt to use it for
    the VOICE channel, an InvalidRequestException error occurs."""

    VOICE = "VOICE"
    CHAT = "CHAT"

    __str__ = str.__str__


ChannelListRealtimeContactAnalysisSegmentsV2ResponseOrStr: TypeAlias = Annotated[
    ChannelListRealtimeContactAnalysisSegmentsV2Response | str,
    open_enum_validator(ChannelListRealtimeContactAnalysisSegmentsV2Response),
]
