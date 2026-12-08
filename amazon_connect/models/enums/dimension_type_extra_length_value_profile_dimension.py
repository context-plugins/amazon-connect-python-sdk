from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionTypeExtraLengthValueProfileDimension(str, Enum):
    """The action to segment with."""

    INCLUSIVE = "INCLUSIVE"
    EXCLUSIVE = "EXCLUSIVE"
    CONTAINS = "CONTAINS"
    BEGINS_WITH = "BEGINS_WITH"
    ENDS_WITH = "ENDS_WITH"

    __str__ = str.__str__


DimensionTypeExtraLengthValueProfileDimensionOrStr: TypeAlias = Annotated[
    DimensionTypeExtraLengthValueProfileDimension | str,
    open_enum_validator(DimensionTypeExtraLengthValueProfileDimension),
]
