from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRecommenderFilterSummary(str, Enum):
    """The current operational status of the recommender filter."""

    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusRecommenderFilterSummaryOrStr: TypeAlias = Annotated[
    StatusRecommenderFilterSummary | str, open_enum_validator(StatusRecommenderFilterSummary)
]
