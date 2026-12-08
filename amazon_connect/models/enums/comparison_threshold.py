from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonThreshold(str, Enum):
    """The type of comparison. Only "less than" (LT) comparisons are supported."""

    LT = "LT"

    __str__ = str.__str__


ComparisonThresholdOrStr: TypeAlias = Annotated[ComparisonThreshold | str, open_enum_validator(ComparisonThreshold)]
