from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PositiveTrendIndicator(str, Enum):
    """How an increase in the metric value should be interpreted. Valid values: POSITIVE, NEUTRAL, NEGATIVE."""

    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    NEUTRAL = "NEUTRAL"

    __str__ = str.__str__


PositiveTrendIndicatorOrStr: TypeAlias = Annotated[
    PositiveTrendIndicator | str, open_enum_validator(PositiveTrendIndicator)
]
