from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueLockLevelDataTablesRequestUpdateDataTableMetadata(str, Enum):
    """The updated value lock level for the data table. One of DATA_TABLE, PRIMARY_VALUE, ATTRIBUTE, VALUE, and NONE."""

    NONE = "NONE"
    DATA_TABLE = "DATA_TABLE"
    PRIMARY_VALUE = "PRIMARY_VALUE"
    ATTRIBUTE = "ATTRIBUTE"
    VALUE = "VALUE"

    __str__ = str.__str__


ValueLockLevelDataTablesRequestUpdateDataTableMetadataOrStr: TypeAlias = Annotated[
    ValueLockLevelDataTablesRequestUpdateDataTableMetadata | str,
    open_enum_validator(ValueLockLevelDataTablesRequestUpdateDataTableMetadata),
]
