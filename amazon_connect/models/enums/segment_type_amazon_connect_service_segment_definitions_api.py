from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SegmentTypeAmazonConnectServiceSegmentDefinitionsApi(str, Enum):
    """The segment type. Classic : Segments created using traditional SegmentGroup structure Enhanced : Segments created
    using SQL queries"""

    CLASSIC = "CLASSIC"
    ENHANCED = "ENHANCED"

    __str__ = str.__str__


SegmentTypeAmazonConnectServiceSegmentDefinitionsApiOrStr: TypeAlias = Annotated[
    SegmentTypeAmazonConnectServiceSegmentDefinitionsApi | str,
    open_enum_validator(SegmentTypeAmazonConnectServiceSegmentDefinitionsApi),
]
