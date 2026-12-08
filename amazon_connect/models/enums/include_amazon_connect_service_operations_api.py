from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeAmazonConnectServiceOperationsApi(str, Enum):
    """Define whether to include or exclude the profiles that fit the segment criteria."""

    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    __str__ = str.__str__


IncludeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    IncludeAmazonConnectServiceOperationsApi | str, open_enum_validator(IncludeAmazonConnectServiceOperationsApi)
]
