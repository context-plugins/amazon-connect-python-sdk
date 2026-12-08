from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TagKeyComparisonType(str, Enum):
    """The type of comparison to be made when evaluating the tag key in tag search condition."""

    STARTS_WITH = "STARTS_WITH"
    CONTAINS = "CONTAINS"
    EXACT = "EXACT"

    __str__ = str.__str__


TagKeyComparisonTypeOrStr: TypeAlias = Annotated[TagKeyComparisonType | str, open_enum_validator(TagKeyComparisonType)]
