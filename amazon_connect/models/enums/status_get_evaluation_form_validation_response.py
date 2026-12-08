from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetEvaluationFormValidationResponse(str, Enum):
    """The current status of the validation process. Valid values: IN_PROGRESS, COMPLETED, FAILED."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusGetEvaluationFormValidationResponseOrStr: TypeAlias = Annotated[
    StatusGetEvaluationFormValidationResponse | str, open_enum_validator(StatusGetEvaluationFormValidationResponse)
]
