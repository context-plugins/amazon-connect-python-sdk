from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.value_lock_level_data_tables_request_update_data_table_metadata import (
    ValueLockLevelDataTablesRequestUpdateDataTableMetadataOrStr,
)


class DataTablesRequestUpdateDataTableMetadata(SdkBaseModel):
    name: str = Field(alias="Name")
    """The updated name for the data table. Must conform to Connect human readable string specification and have 1-127
    characters. Must be unique for the instance using case-insensitive comparison."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The updated description for the data table. Must conform to Connect human readable string specification and have
    0-250 characters."""

    value_lock_level: ValueLockLevelDataTablesRequestUpdateDataTableMetadataOrStr = Field(alias="ValueLockLevel")
    """The updated value lock level for the data table. One of DATA_TABLE, PRIMARY_VALUE, ATTRIBUTE, VALUE, and NONE."""

    time_zone: str = Field(alias="TimeZone")
    """The updated IANA timezone identifier to use when resolving time based dynamic values."""


class DataTablesRequestUpdateDataTableMetadataDict(TypedDict):
    name: str
    description: NotRequired[str]
    value_lock_level: ValueLockLevelDataTablesRequestUpdateDataTableMetadataOrStr
    time_zone: str
