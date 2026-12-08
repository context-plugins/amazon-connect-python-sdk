from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DisplayAsEvaluationFormMultiSelectQuestionProperties(str, Enum):
    """Display format for the multi-select question."""

    DROPDOWN = "DROPDOWN"
    CHECKBOX = "CHECKBOX"

    __str__ = str.__str__


DisplayAsEvaluationFormMultiSelectQuestionPropertiesOrStr: TypeAlias = Annotated[
    DisplayAsEvaluationFormMultiSelectQuestionProperties | str,
    open_enum_validator(DisplayAsEvaluationFormMultiSelectQuestionProperties),
]
