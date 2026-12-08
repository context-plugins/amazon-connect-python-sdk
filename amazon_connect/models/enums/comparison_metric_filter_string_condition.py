from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonMetricFilterStringCondition(str, Enum):
    """The comparison operator. Valid values: MATCHES_ANY (matches any of the specified values) | MATCHES_NONE (matches
    none of the specified values)."""

    MATCHES_ANY = "MATCHES_ANY"
    MATCHES_NONE = "MATCHES_NONE"

    __str__ = str.__str__


ComparisonMetricFilterStringConditionOrStr: TypeAlias = Annotated[
    ComparisonMetricFilterStringCondition | str, open_enum_validator(ComparisonMetricFilterStringCondition)
]
