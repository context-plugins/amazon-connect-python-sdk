from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceCategory(str, Enum):
    """The performance category for the score."""

    NEEDS_IMPROVEMENT = "NEEDS_IMPROVEMENT"
    EXCEEDS_EXPECTATIONS = "EXCEEDS_EXPECTATIONS"

    __str__ = str.__str__


PerformanceCategoryOrStr: TypeAlias = Annotated[PerformanceCategory | str, open_enum_validator(PerformanceCategory)]
