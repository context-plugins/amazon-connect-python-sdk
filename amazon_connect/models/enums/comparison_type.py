from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonType(str, Enum):
    """The type of comparison to be made when evaluating the string condition."""

    STARTS_WITH = "STARTS_WITH"
    CONTAINS = "CONTAINS"
    EXACT = "EXACT"

    __str__ = str.__str__


ComparisonTypeOrStr: TypeAlias = Annotated[ComparisonType | str, open_enum_validator(ComparisonType)]
