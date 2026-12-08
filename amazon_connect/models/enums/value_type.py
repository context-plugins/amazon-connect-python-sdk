from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueType(str, Enum):
    """The type of value allowed for this attribute. Must be one of TEXT, TEXT_LIST, NUMBER, NUMBER_LIST, or BOOLEAN.
    Determines how values are validated and processed."""

    TEXT = "TEXT"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    TEXT_LIST = "TEXT_LIST"
    NUMBER_LIST = "NUMBER_LIST"

    __str__ = str.__str__


ValueTypeOrStr: TypeAlias = Annotated[ValueType | str, open_enum_validator(ValueType)]
