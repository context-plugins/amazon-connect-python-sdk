from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .watchlist_summary import WatchlistSummary, WatchlistSummaryDict


class ListWatchlistsResponse(SdkBaseModel):
    watchlist_summaries: Optional[list[WatchlistSummary]] = Field(default=UNSET, alias="WatchlistSummaries")
    """A list that contains details about each watchlist in the Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged. Each pagination token expires after 24 hours."""


class ListWatchlistsResponseDict(TypedDict):
    watchlist_summaries: NotRequired[list[WatchlistSummaryDict]]
    next_token: NotRequired[str]
