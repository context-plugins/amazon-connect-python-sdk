from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeWatchlist(str, Enum):
    VOICE_ID_DESCRIBE_WATCHLIST = "VoiceID.DescribeWatchlist"

    __str__ = str.__str__


XAmzTargetDescribeWatchlistOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeWatchlist | str, open_enum_validator(XAmzTargetDescribeWatchlist)
]
