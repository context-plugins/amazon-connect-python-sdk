from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWatchlists(str, Enum):
    VOICE_ID_LIST_WATCHLISTS = "VoiceID.ListWatchlists"

    __str__ = str.__str__


XAmzTargetListWatchlistsOrStr: TypeAlias = Annotated[
    XAmzTargetListWatchlists | str, open_enum_validator(XAmzTargetListWatchlists)
]
