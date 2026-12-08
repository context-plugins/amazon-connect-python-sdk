from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_summary import RuleSummary, RuleSummaryDict


class ListRulesResponse(SdkBaseModel):
    rule_summary_list: list[RuleSummary] = Field(alias="RuleSummaryList")
    """Summary information about a rule."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListRulesResponseDict(TypedDict):
    rule_summary_list: list[RuleSummaryDict]
    next_token: NotRequired[str]
