from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionTypeBefore(str, Enum):
    """The action to segment with."""

    INCLUSIVE = "INCLUSIVE"
    EXCLUSIVE = "EXCLUSIVE"
    CONTAINS = "CONTAINS"
    BEGINS_WITH = "BEGINS_WITH"
    ENDS_WITH = "ENDS_WITH"
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"
    NOT_BETWEEN = "NOT_BETWEEN"
    ON = "ON"
    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"
    LESS_THAN_OR_EQUAL = "LESS_THAN_OR_EQUAL"
    EQUAL = "EQUAL"
    LIST_CONTAINS = "LIST_CONTAINS"
    LIST_CONTAINS_ALL = "LIST_CONTAINS_ALL"

    __str__ = str.__str__


DimensionTypeBeforeOrStr: TypeAlias = Annotated[DimensionTypeBefore | str, open_enum_validator(DimensionTypeBefore)]
