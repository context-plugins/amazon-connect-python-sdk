from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateWatchlist(str, Enum):
    VOICE_ID_UPDATE_WATCHLIST = "VoiceID.UpdateWatchlist"

    __str__ = str.__str__


XAmzTargetUpdateWatchlistOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateWatchlist | str, open_enum_validator(XAmzTargetUpdateWatchlist)
]
