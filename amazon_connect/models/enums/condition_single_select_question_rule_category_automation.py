from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionSingleSelectQuestionRuleCategoryAutomation(str, Enum):
    """The condition to apply for the automation option. If the condition is PRESENT, then the option is applied when
    the contact data includes the category. Similarly, if the condition is NOT_PRESENT, then the option is applied when
    the contact data does not include the category."""

    PRESENT = "PRESENT"
    NOT_PRESENT = "NOT_PRESENT"

    __str__ = str.__str__


ConditionSingleSelectQuestionRuleCategoryAutomationOrStr: TypeAlias = Annotated[
    ConditionSingleSelectQuestionRuleCategoryAutomation | str,
    open_enum_validator(ConditionSingleSelectQuestionRuleCategoryAutomation),
]
