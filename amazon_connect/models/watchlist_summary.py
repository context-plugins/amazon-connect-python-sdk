from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WatchlistSummary(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="DomainId")
    """The identifier of the domain that contains the watchlist."""

    watchlist_id: Optional[str] = Field(default=UNSET, alias="WatchlistId")
    """The identifier of the watchlist."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the watchlist."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the watchlist."""

    default_watchlist: Optional[bool] = Field(default=UNSET, alias="DefaultWatchlist")
    """Whether the specified watchlist is the default watchlist of a domain."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the watchlist was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp of when the watchlist was last updated."""


class WatchlistSummaryDict(TypedDict):
    domain_id: NotRequired[str]
    watchlist_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    default_watchlist: NotRequired[bool]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
