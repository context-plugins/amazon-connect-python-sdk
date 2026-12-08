from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEvaluationSearchSummary(str, Enum):
    """The status of the evaluation."""

    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    REVIEW_REQUESTED = "REVIEW_REQUESTED"
    UNDER_REVIEW = "UNDER_REVIEW"

    __str__ = str.__str__


StatusEvaluationSearchSummaryOrStr: TypeAlias = Annotated[
    StatusEvaluationSearchSummary | str, open_enum_validator(StatusEvaluationSearchSummary)
]
