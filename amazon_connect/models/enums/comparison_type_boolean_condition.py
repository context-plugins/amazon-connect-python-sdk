from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonTypeBooleanCondition(str, Enum):
    """Boolean property comparison type."""

    IS_TRUE = "IS_TRUE"
    IS_FALSE = "IS_FALSE"

    __str__ = str.__str__


ComparisonTypeBooleanConditionOrStr: TypeAlias = Annotated[
    ComparisonTypeBooleanCondition | str, open_enum_validator(ComparisonTypeBooleanCondition)
]
