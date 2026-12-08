from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonTypeDecimalCondition(str, Enum):
    """The type of comparison to be made when evaluating the decimal condition."""

    GREATER_OR_EQUAL = "GREATER_OR_EQUAL"
    GREATER = "GREATER"
    LESSER_OR_EQUAL = "LESSER_OR_EQUAL"
    LESSER = "LESSER"
    EQUAL = "EQUAL"
    NOT_EQUAL = "NOT_EQUAL"
    RANGE = "RANGE"

    __str__ = str.__str__


ComparisonTypeDecimalConditionOrStr: TypeAlias = Annotated[
    ComparisonTypeDecimalCondition | str, open_enum_validator(ComparisonTypeDecimalCondition)
]
