from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_automation_rule_category import EvaluationAutomationRuleCategory, EvaluationAutomationRuleCategoryDict


class EvaluationContactLensAnswerAnalysisDetails(SdkBaseModel):
    matched_rule_categories: Optional[list[EvaluationAutomationRuleCategory]] = Field(
        default=UNSET, alias="MatchedRuleCategories"
    )
    """A list of match rule categories."""


class EvaluationContactLensAnswerAnalysisDetailsDict(TypedDict):
    matched_rule_categories: NotRequired[list[EvaluationAutomationRuleCategoryDict]]
