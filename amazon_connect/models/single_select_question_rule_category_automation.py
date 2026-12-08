from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.condition_single_select_question_rule_category_automation import (
    ConditionSingleSelectQuestionRuleCategoryAutomationOrStr,
)


class SingleSelectQuestionRuleCategoryAutomation(SdkBaseModel):
    category: str = Field(alias="Category")
    """The category name, as defined in Rules. This is equivalent to a conversational analytics rule with the same name:
    the automation option is applied based on whether that rule matched the contact. For more information about creating
    rules, see Create rules in the Connect Customer Administrator Guide."""

    condition: ConditionSingleSelectQuestionRuleCategoryAutomationOrStr = Field(alias="Condition")
    """The condition to apply for the automation option. If the condition is PRESENT, then the option is applied when
    the contact data includes the category. Similarly, if the condition is NOT_PRESENT, then the option is applied when
    the contact data does not include the category."""

    option_ref_id: str = Field(alias="OptionRefId")
    """The identifier of the answer option."""


class SingleSelectQuestionRuleCategoryAutomationDict(TypedDict):
    category: str
    condition: ConditionSingleSelectQuestionRuleCategoryAutomationOrStr
    option_ref_id: str
