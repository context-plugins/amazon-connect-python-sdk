from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueTypeDataTableValueSummary(str, Enum):
    """The summary's value type."""

    TEXT = "TEXT"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    TEXT_LIST = "TEXT_LIST"
    NUMBER_LIST = "NUMBER_LIST"

    __str__ = str.__str__


ValueTypeDataTableValueSummaryOrStr: TypeAlias = Annotated[
    ValueTypeDataTableValueSummary | str, open_enum_validator(ValueTypeDataTableValueSummary)
]
