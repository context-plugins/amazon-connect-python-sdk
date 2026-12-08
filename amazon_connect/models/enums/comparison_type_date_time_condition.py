from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonTypeDateTimeCondition(str, Enum):
    """Datetime property comparison type."""

    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    GREATER_THAN_OR_EQUAL_TO = "GREATER_THAN_OR_EQUAL_TO"
    LESS_THAN_OR_EQUAL_TO = "LESS_THAN_OR_EQUAL_TO"
    EQUAL_TO = "EQUAL_TO"
    RANGE = "RANGE"

    __str__ = str.__str__


ComparisonTypeDateTimeConditionOrStr: TypeAlias = Annotated[
    ComparisonTypeDateTimeCondition | str, open_enum_validator(ComparisonTypeDateTimeCondition)
]
