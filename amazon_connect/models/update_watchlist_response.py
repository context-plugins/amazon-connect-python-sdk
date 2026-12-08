from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .watchlist import Watchlist, WatchlistDict


class UpdateWatchlistResponse(SdkBaseModel):
    watchlist: Optional[Watchlist] = Field(default=UNSET, alias="Watchlist")


class UpdateWatchlistResponseDict(TypedDict):
    watchlist: NotRequired[WatchlistDict]
