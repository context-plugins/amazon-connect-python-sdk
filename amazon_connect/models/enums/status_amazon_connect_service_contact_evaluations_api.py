from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceContactEvaluationsApi(str, Enum):
    """The status of the suggested answer. D"""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


StatusAmazonConnectServiceContactEvaluationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceContactEvaluationsApi | str,
    open_enum_validator(StatusAmazonConnectServiceContactEvaluationsApi),
]
