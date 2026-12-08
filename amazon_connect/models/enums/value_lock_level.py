from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueLockLevel(str, Enum):
    """The data level that concurrent value edits are locked on. One of DATA_TABLE, PRIMARY_VALUE, ATTRIBUTE, VALUE, and
    NONE. Determines how concurrent edits are handled when multiple users attempt to modify values simultaneously."""

    NONE = "NONE"
    DATA_TABLE = "DATA_TABLE"
    PRIMARY_VALUE = "PRIMARY_VALUE"
    ATTRIBUTE = "ATTRIBUTE"
    VALUE = "VALUE"

    __str__ = str.__str__


ValueLockLevelOrStr: TypeAlias = Annotated[ValueLockLevel | str, open_enum_validator(ValueLockLevel)]
