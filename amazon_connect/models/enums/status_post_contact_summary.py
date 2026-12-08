from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPostContactSummary(str, Enum):
    """Whether the summary was successfully COMPLETED or FAILED to be generated."""

    FAILED = "FAILED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StatusPostContactSummaryOrStr: TypeAlias = Annotated[
    StatusPostContactSummary | str, open_enum_validator(StatusPostContactSummary)
]
