from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LatestValidationStatus(str, Enum):
    """The status of the most recent validation run for this evaluation form. Valid values: IN_PROGRESS, COMPLETED,
    FAILED."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


LatestValidationStatusOrStr: TypeAlias = Annotated[
    LatestValidationStatus | str, open_enum_validator(LatestValidationStatus)
]
