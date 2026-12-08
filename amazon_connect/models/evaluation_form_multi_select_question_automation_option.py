from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .multi_select_question_rule_category_automation import (
    MultiSelectQuestionRuleCategoryAutomation,
    MultiSelectQuestionRuleCategoryAutomationDict,
)


class EvaluationFormMultiSelectQuestionAutomationOption(SdkBaseModel):
    """Exactly one member is set."""

    rule_category: Optional[MultiSelectQuestionRuleCategoryAutomation] = Field(default=UNSET, alias="RuleCategory")


class EvaluationFormMultiSelectQuestionAutomationOptionDict(TypedDict):
    rule_category: NotRequired[MultiSelectQuestionRuleCategoryAutomationDict]
