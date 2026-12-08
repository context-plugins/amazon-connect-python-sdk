from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRecommenderSchemaSummary(str, Enum):
    """The current operational status of the recommender schema."""

    ACTIVE = "ACTIVE"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusRecommenderSchemaSummaryOrStr: TypeAlias = Annotated[
    StatusRecommenderSchemaSummary | str, open_enum_validator(StatusRecommenderSchemaSummary)
]
