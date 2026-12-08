from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WatchlistDetails(SdkBaseModel):
    default_watchlist_id: str = Field(alias="DefaultWatchlistId")
    """The identifier of the default watchlist."""


class WatchlistDetailsDict(TypedDict):
    default_watchlist_id: str
