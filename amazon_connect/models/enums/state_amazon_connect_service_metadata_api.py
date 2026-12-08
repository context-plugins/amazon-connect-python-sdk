from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonConnectServiceMetadataApi(str, Enum):
    """The state of flow module."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateAmazonConnectServiceMetadataApiOrStr: TypeAlias = Annotated[
    StateAmazonConnectServiceMetadataApi | str, open_enum_validator(StateAmazonConnectServiceMetadataApi)
]
