from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusContactEvaluation(str, Enum):
    """The status of the evaluation."""

    COMPLETE = "COMPLETE"
    IN_PROGRESS = "IN_PROGRESS"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusContactEvaluationOrStr: TypeAlias = Annotated[
    StatusContactEvaluation | str, open_enum_validator(StatusContactEvaluation)
]
