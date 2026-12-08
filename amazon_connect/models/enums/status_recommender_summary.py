from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRecommenderSummary(str, Enum):
    """The current operational status of the recommender."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    INACTIVE = "INACTIVE"
    STARTING = "STARTING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusRecommenderSummaryOrStr: TypeAlias = Annotated[
    StatusRecommenderSummary | str, open_enum_validator(StatusRecommenderSummary)
]
