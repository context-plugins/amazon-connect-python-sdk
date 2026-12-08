from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitAmazonConnectServiceContentApi(str, Enum):
    """The updated display unit for the metric."""

    INTEGER = "INTEGER"
    DOUBLE = "DOUBLE"
    PERCENT = "PERCENT"
    SECONDS = "SECONDS"

    __str__ = str.__str__


UnitAmazonConnectServiceContentApiOrStr: TypeAlias = Annotated[
    UnitAmazonConnectServiceContentApi | str, open_enum_validator(UnitAmazonConnectServiceContentApi)
]
