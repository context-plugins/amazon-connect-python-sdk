from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEvaluationStatusEvaluationSummary(str, Enum):
    """The status of the contact auto evaluation."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


AutoEvaluationStatusEvaluationSummaryOrStr: TypeAlias = Annotated[
    AutoEvaluationStatusEvaluationSummary | str, open_enum_validator(AutoEvaluationStatusEvaluationSummary)
]
