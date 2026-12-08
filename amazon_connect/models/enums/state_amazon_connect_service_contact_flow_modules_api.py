from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonConnectServiceContactFlowModulesApi(str, Enum):
    """The type of flow module."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateAmazonConnectServiceContactFlowModulesApiOrStr: TypeAlias = Annotated[
    StateAmazonConnectServiceContactFlowModulesApi | str,
    open_enum_validator(StateAmazonConnectServiceContactFlowModulesApi),
]
