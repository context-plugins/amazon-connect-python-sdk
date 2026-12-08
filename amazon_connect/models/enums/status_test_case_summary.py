from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTestCaseSummary(str, Enum):
    """The status of the test case."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusTestCaseSummaryOrStr: TypeAlias = Annotated[
    StatusTestCaseSummary | str, open_enum_validator(StatusTestCaseSummary)
]
