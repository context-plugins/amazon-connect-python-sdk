from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEvaluationFormScoringStrategy(str, Enum):
    """The scoring status of the evaluation form."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusEvaluationFormScoringStrategyOrStr: TypeAlias = Annotated[
    StatusEvaluationFormScoringStrategy | str, open_enum_validator(StatusEvaluationFormScoringStrategy)
]
