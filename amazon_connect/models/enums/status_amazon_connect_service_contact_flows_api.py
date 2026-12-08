from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceContactFlowsApi(str, Enum):
    """The status of the flow."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusAmazonConnectServiceContactFlowsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceContactFlowsApi | str, open_enum_validator(StatusAmazonConnectServiceContactFlowsApi)
]
