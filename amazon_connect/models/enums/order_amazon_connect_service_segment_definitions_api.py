from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderAmazonConnectServiceSegmentDefinitionsApi(str, Enum):
    """The sort order for the attribute (ascending or descending)."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrderAmazonConnectServiceSegmentDefinitionsApiOrStr: TypeAlias = Annotated[
    OrderAmazonConnectServiceSegmentDefinitionsApi | str,
    open_enum_validator(OrderAmazonConnectServiceSegmentDefinitionsApi),
]
