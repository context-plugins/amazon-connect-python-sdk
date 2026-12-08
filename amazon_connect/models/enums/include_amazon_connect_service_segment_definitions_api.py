from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeAmazonConnectServiceSegmentDefinitionsApi(str, Enum):
    """Defines whether to include or exclude the profiles that fit the segment criteria."""

    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    __str__ = str.__str__


IncludeAmazonConnectServiceSegmentDefinitionsApiOrStr: TypeAlias = Annotated[
    IncludeAmazonConnectServiceSegmentDefinitionsApi | str,
    open_enum_validator(IncludeAmazonConnectServiceSegmentDefinitionsApi),
]
