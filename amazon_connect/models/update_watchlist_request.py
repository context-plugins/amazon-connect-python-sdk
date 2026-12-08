from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateWatchlistRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the watchlist."""

    watchlist_id: str = Field(alias="WatchlistId")
    """The identifier of the watchlist to be updated."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the watchlist."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description about this watchlist."""


class UpdateWatchlistRequestDict(TypedDict):
    domain_id: str
    watchlist_id: str
    name: NotRequired[str]
    description: NotRequired[str]
