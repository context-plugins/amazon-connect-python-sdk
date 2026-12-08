from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonConnectServiceWatchlistApi(str, Enum):
    VOICE_ID_CREATE_WATCHLIST = "VoiceID.CreateWatchlist"

    __str__ = str.__str__


XAmzTargetAmazonConnectServiceWatchlistApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonConnectServiceWatchlistApi | str, open_enum_validator(XAmzTargetAmazonConnectServiceWatchlistApi)
]
