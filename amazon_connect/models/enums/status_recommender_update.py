from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRecommenderUpdate(str, Enum):
    """The current status of the recommender update operation."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    INACTIVE = "INACTIVE"
    STARTING = "STARTING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusRecommenderUpdateOrStr: TypeAlias = Annotated[
    StatusRecommenderUpdate | str, open_enum_validator(StatusRecommenderUpdate)
]
