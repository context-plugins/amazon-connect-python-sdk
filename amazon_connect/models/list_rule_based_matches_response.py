from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRuleBasedMatchesResponse(SdkBaseModel):
    match_ids: Optional[list[str]] = Field(default=UNSET, alias="MatchIds")
    """The list of MatchIds for the given domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous ListRuleBasedMatches API call."""


class ListRuleBasedMatchesResponseDict(TypedDict):
    match_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
