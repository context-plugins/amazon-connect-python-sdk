from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceOperationsApi(str, Enum):
    """Workflow step status for APPFLOW_INTEGRATION workflow."""

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    SPLIT = "SPLIT"
    RETRY = "RETRY"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceOperationsApi | str, open_enum_validator(StatusAmazonConnectServiceOperationsApi)
]
