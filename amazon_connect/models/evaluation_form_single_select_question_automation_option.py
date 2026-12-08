from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .single_select_question_rule_category_automation import (
    SingleSelectQuestionRuleCategoryAutomation,
    SingleSelectQuestionRuleCategoryAutomationDict,
)


class EvaluationFormSingleSelectQuestionAutomationOption(SdkBaseModel):
    """Exactly one member is set."""

    rule_category: Optional[SingleSelectQuestionRuleCategoryAutomation] = Field(default=UNSET, alias="RuleCategory")


class EvaluationFormSingleSelectQuestionAutomationOptionDict(TypedDict):
    rule_category: NotRequired[SingleSelectQuestionRuleCategoryAutomationDict]
