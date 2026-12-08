from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWatchlist(str, Enum):
    VOICE_ID_DELETE_WATCHLIST = "VoiceID.DeleteWatchlist"

    __str__ = str.__str__


XAmzTargetDeleteWatchlistOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWatchlist | str, open_enum_validator(XAmzTargetDeleteWatchlist)
]
