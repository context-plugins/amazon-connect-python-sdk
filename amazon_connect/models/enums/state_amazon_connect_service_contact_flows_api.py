from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonConnectServiceContactFlowsApi(str, Enum):
    """The type of flow."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateAmazonConnectServiceContactFlowsApiOrStr: TypeAlias = Annotated[
    StateAmazonConnectServiceContactFlowsApi | str, open_enum_validator(StateAmazonConnectServiceContactFlowsApi)
]
