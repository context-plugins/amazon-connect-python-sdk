from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_rule_summary import CaseRuleSummary, CaseRuleSummaryDict


class ListCaseRulesResponse(SdkBaseModel):
    case_rules: list[CaseRuleSummary] = Field(alias="caseRules")
    """A list of field summary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""


class ListCaseRulesResponseDict(TypedDict):
    case_rules: list[CaseRuleSummaryDict]
    next_token: NotRequired[str]
