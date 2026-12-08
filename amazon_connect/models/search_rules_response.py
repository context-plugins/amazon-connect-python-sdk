from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_search_summary import RuleSearchSummary, RuleSearchSummaryDict


class SearchRulesResponse(SdkBaseModel):
    rules: list[RuleSearchSummary] = Field(alias="Rules")
    """Information about the rules."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of rules which matched your search query."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class SearchRulesResponseDict(TypedDict):
    rules: list[RuleSearchSummaryDict]
    approximate_total_count: NotRequired[int]
    next_token: NotRequired[str]
