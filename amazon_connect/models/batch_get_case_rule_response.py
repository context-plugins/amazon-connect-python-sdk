from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_rule_error import CaseRuleError, CaseRuleErrorDict
from .get_case_rule_response import GetCaseRuleResponse, GetCaseRuleResponseDict


class BatchGetCaseRuleResponse(SdkBaseModel):
    case_rules: list[GetCaseRuleResponse] = Field(alias="caseRules")
    """A list of detailed case rule information."""

    errors: list[CaseRuleError]
    """A list of case rule errors."""

    unprocessed_case_rules: Optional[list[str]] = Field(default=UNSET, alias="unprocessedCaseRules")
    """A list of unprocessed case rule identifiers."""


class BatchGetCaseRuleResponseDict(TypedDict):
    case_rules: list[GetCaseRuleResponseDict]
    errors: list[CaseRuleErrorDict]
    unprocessed_case_rules: NotRequired[list[str]]
