from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.condition_multi_select_question_rule_category_automation import (
    ConditionMultiSelectQuestionRuleCategoryAutomationOrStr,
)


class MultiSelectQuestionRuleCategoryAutomation(SdkBaseModel):
    category: str = Field(alias="Category")
    """The category name for this automation rule."""

    condition: ConditionMultiSelectQuestionRuleCategoryAutomationOrStr = Field(alias="Condition")
    """The condition for this automation rule."""

    option_ref_ids: list[str] = Field(alias="OptionRefIds")
    """Reference IDs of options for this automation rule."""


class MultiSelectQuestionRuleCategoryAutomationDict(TypedDict):
    category: str
    condition: ConditionMultiSelectQuestionRuleCategoryAutomationOrStr
    option_ref_ids: list[str]
