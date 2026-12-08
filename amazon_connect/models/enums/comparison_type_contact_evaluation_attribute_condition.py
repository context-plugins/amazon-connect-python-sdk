from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonTypeContactEvaluationAttributeCondition(str, Enum):
    """The comparison type for the condition."""

    EXACT = "EXACT"

    __str__ = str.__str__


ComparisonTypeContactEvaluationAttributeConditionOrStr: TypeAlias = Annotated[
    ComparisonTypeContactEvaluationAttributeCondition | str,
    open_enum_validator(ComparisonTypeContactEvaluationAttributeCondition),
]
