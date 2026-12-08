from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionTypeAmazonConnectServiceOperationsApi(str, Enum):
    """The action to segment on."""

    INCLUSIVE = "INCLUSIVE"
    EXCLUSIVE = "EXCLUSIVE"
    CONTAINS = "CONTAINS"
    BEGINS_WITH = "BEGINS_WITH"
    ENDS_WITH = "ENDS_WITH"

    __str__ = str.__str__


DimensionTypeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    DimensionTypeAmazonConnectServiceOperationsApi | str,
    open_enum_validator(DimensionTypeAmazonConnectServiceOperationsApi),
]
