from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceCategoryAmazonConnectServiceOperationsApi(str, Enum):
    """The performance category for the evaluation score."""

    NEEDS_IMPROVEMENT = "NEEDS_IMPROVEMENT"
    EXCEEDS_EXPECTATIONS = "EXCEEDS_EXPECTATIONS"

    __str__ = str.__str__


PerformanceCategoryAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    PerformanceCategoryAmazonConnectServiceOperationsApi | str,
    open_enum_validator(PerformanceCategoryAmazonConnectServiceOperationsApi),
]
