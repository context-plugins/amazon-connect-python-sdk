from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionMultiSelectQuestionRuleCategoryAutomation(str, Enum):
    """The condition for this automation rule."""

    PRESENT = "PRESENT"
    NOT_PRESENT = "NOT_PRESENT"

    __str__ = str.__str__


ConditionMultiSelectQuestionRuleCategoryAutomationOrStr: TypeAlias = Annotated[
    ConditionMultiSelectQuestionRuleCategoryAutomation | str,
    open_enum_validator(ConditionMultiSelectQuestionRuleCategoryAutomation),
]
