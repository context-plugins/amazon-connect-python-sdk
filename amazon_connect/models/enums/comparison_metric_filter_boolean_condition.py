from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonMetricFilterBooleanCondition(str, Enum):
    """The comparison operator. Valid values: IS_TRUE (matches when the field is true) | IS_FALSE (matches when the
    field is false)."""

    IS_TRUE = "IS_TRUE"
    IS_FALSE = "IS_FALSE"

    __str__ = str.__str__


ComparisonMetricFilterBooleanConditionOrStr: TypeAlias = Annotated[
    ComparisonMetricFilterBooleanCondition | str, open_enum_validator(ComparisonMetricFilterBooleanCondition)
]
