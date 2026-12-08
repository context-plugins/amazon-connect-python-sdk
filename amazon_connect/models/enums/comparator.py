from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Comparator(str, Enum):
    """A comparator to be used against list of values."""

    IN = "IN"
    NOT_IN = "NOT_IN"
    ALL_IN = "ALL_IN"
    EXACT = "EXACT"

    __str__ = str.__str__


ComparatorOrStr: TypeAlias = Annotated[Comparator | str, open_enum_validator(Comparator)]
