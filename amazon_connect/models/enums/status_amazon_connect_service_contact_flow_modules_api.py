from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceContactFlowModulesApi(str, Enum):
    """The status of the flow module."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusAmazonConnectServiceContactFlowModulesApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceContactFlowModulesApi | str,
    open_enum_validator(StatusAmazonConnectServiceContactFlowModulesApi),
]
