from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueTypeDataTablesAttributesAttributeNameRequest(str, Enum):
    """The updated value type for the attribute. When changing value types, existing values are not deleted but may
    return default values if incompatible."""

    TEXT = "TEXT"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    TEXT_LIST = "TEXT_LIST"
    NUMBER_LIST = "NUMBER_LIST"

    __str__ = str.__str__


ValueTypeDataTablesAttributesAttributeNameRequestOrStr: TypeAlias = Annotated[
    ValueTypeDataTablesAttributesAttributeNameRequest | str,
    open_enum_validator(ValueTypeDataTablesAttributesAttributeNameRequest),
]
