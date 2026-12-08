from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueTypeDataTablesAttributesRequest(str, Enum):
    """The type of value allowed or the resultant type after the value's expression is evaluated. Must be one of TEXT,
    TEXT_LIST, NUMBER, NUMBER_LIST, and BOOLEAN."""

    TEXT = "TEXT"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    TEXT_LIST = "TEXT_LIST"
    NUMBER_LIST = "NUMBER_LIST"

    __str__ = str.__str__


ValueTypeDataTablesAttributesRequestOrStr: TypeAlias = Annotated[
    ValueTypeDataTablesAttributesRequest | str, open_enum_validator(ValueTypeDataTablesAttributesRequest)
]
