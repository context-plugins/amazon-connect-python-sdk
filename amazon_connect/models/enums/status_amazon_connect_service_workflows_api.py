from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceWorkflowsApi(str, Enum):
    """Status of workflow execution."""

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    SPLIT = "SPLIT"
    RETRY = "RETRY"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusAmazonConnectServiceWorkflowsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceWorkflowsApi | str, open_enum_validator(StatusAmazonConnectServiceWorkflowsApi)
]
