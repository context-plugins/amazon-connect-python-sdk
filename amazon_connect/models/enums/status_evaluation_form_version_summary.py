from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEvaluationFormVersionSummary(str, Enum):
    """The status of the evaluation form."""

    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusEvaluationFormVersionSummaryOrStr: TypeAlias = Annotated[
    StatusEvaluationFormVersionSummary | str, open_enum_validator(StatusEvaluationFormVersionSummary)
]
