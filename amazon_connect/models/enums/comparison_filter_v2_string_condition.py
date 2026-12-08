from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonFilterV2StringCondition(str, Enum):
    """The string condition."""

    NOT_EXISTS = "NOT_EXISTS"

    __str__ = str.__str__


ComparisonFilterV2StringConditionOrStr: TypeAlias = Annotated[
    ComparisonFilterV2StringCondition | str, open_enum_validator(ComparisonFilterV2StringCondition)
]
