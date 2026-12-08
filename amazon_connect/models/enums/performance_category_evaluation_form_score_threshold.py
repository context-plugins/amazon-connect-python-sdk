from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceCategoryEvaluationFormScoreThreshold(str, Enum):
    """The performance category name."""

    NEEDS_IMPROVEMENT = "NEEDS_IMPROVEMENT"
    EXCEEDS_EXPECTATIONS = "EXCEEDS_EXPECTATIONS"

    __str__ = str.__str__


PerformanceCategoryEvaluationFormScoreThresholdOrStr: TypeAlias = Annotated[
    PerformanceCategoryEvaluationFormScoreThreshold | str,
    open_enum_validator(PerformanceCategoryEvaluationFormScoreThreshold),
]
