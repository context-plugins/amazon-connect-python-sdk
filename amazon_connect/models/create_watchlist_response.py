from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .watchlist import Watchlist, WatchlistDict


class CreateWatchlistResponse(SdkBaseModel):
    watchlist: Optional[Watchlist] = Field(default=UNSET, alias="Watchlist")


class CreateWatchlistResponseDict(TypedDict):
    watchlist: NotRequired[WatchlistDict]
