from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonTypeDateCondition(str, Enum):
    """An object to specify the hours of operation override date condition comparisonType."""

    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    GREATER_THAN_OR_EQUAL_TO = "GREATER_THAN_OR_EQUAL_TO"
    LESS_THAN_OR_EQUAL_TO = "LESS_THAN_OR_EQUAL_TO"
    EQUAL_TO = "EQUAL_TO"

    __str__ = str.__str__


ComparisonTypeDateConditionOrStr: TypeAlias = Annotated[
    ComparisonTypeDateCondition | str, open_enum_validator(ComparisonTypeDateCondition)
]
