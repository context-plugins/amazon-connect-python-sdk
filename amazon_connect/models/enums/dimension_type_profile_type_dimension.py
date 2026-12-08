from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionTypeProfileTypeDimension(str, Enum):
    """The action to segment on."""

    INCLUSIVE = "INCLUSIVE"
    EXCLUSIVE = "EXCLUSIVE"

    __str__ = str.__str__


DimensionTypeProfileTypeDimensionOrStr: TypeAlias = Annotated[
    DimensionTypeProfileTypeDimension | str, open_enum_validator(DimensionTypeProfileTypeDimension)
]
