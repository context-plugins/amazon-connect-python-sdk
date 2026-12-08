from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeAmazonConnectServiceOperationsApi(str, Enum):
    """Defines how to interact with the source data."""

    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    __str__ = str.__str__


SourceTypeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    SourceTypeAmazonConnectServiceOperationsApi | str, open_enum_validator(SourceTypeAmazonConnectServiceOperationsApi)
]
