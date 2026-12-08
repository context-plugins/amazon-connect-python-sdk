from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Comparison(str, Enum):
    """The comparison operator. Valid values: LESSER (less than) | LESSER_OR_EQUAL (less than or equal to) | GREATER
    (greater than) | GREATER_OR_EQUAL (greater than or equal to)."""

    LESSER = "LESSER"
    LESSER_OR_EQUAL = "LESSER_OR_EQUAL"
    GREATER = "GREATER"
    GREATER_OR_EQUAL = "GREATER_OR_EQUAL"

    __str__ = str.__str__


ComparisonOrStr: TypeAlias = Annotated[Comparison | str, open_enum_validator(Comparison)]
