from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionTypeDateDimension(str, Enum):
    """The action to segment with."""

    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"
    NOT_BETWEEN = "NOT_BETWEEN"
    ON = "ON"

    __str__ = str.__str__


DimensionTypeDateDimensionOrStr: TypeAlias = Annotated[
    DimensionTypeDateDimension | str, open_enum_validator(DimensionTypeDateDimension)
]
