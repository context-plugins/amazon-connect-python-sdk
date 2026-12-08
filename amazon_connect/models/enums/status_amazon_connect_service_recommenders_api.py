from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceRecommendersApi(str, Enum):
    """The current status of the recommender, indicating whether it is active, creating, updating, or in another
    state."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    INACTIVE = "INACTIVE"
    STARTING = "STARTING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonConnectServiceRecommendersApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceRecommendersApi | str, open_enum_validator(StatusAmazonConnectServiceRecommendersApi)
]
