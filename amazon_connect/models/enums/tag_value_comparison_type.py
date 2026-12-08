from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TagValueComparisonType(str, Enum):
    """The type of comparison to be made when evaluating the tag value in tag search condition."""

    STARTS_WITH = "STARTS_WITH"
    CONTAINS = "CONTAINS"
    EXACT = "EXACT"

    __str__ = str.__str__


TagValueComparisonTypeOrStr: TypeAlias = Annotated[
    TagValueComparisonType | str, open_enum_validator(TagValueComparisonType)
]
