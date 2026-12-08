from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .match_item import MatchItem, MatchItemDict


class GetMatchesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    match_generation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="MatchGenerationDate")
    """The timestamp this version of Match Result generated."""

    potential_matches: Optional[int] = Field(default=UNSET, alias="PotentialMatches")
    """The number of potential matches found."""

    matches: Optional[list[MatchItem]] = Field(default=UNSET, alias="Matches")
    """The list of matched profiles for this instance."""


class GetMatchesResponseDict(TypedDict):
    next_token: NotRequired[str]
    match_generation_date: NotRequired[RFC3339DateTime]
    potential_matches: NotRequired[int]
    matches: NotRequired[list[MatchItemDict]]
