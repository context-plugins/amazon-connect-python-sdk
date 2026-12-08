from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeWatchlistRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the watchlist."""

    watchlist_id: str = Field(alias="WatchlistId")
    """The identifier of the watchlist that you are describing."""


class DescribeWatchlistRequestDict(TypedDict):
    domain_id: str
    watchlist_id: str
