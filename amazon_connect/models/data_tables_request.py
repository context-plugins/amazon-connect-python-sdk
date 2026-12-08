from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.value_lock_level_data_tables_request import ValueLockLevelDataTablesRequestOrStr


class DataTablesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name for the data table. Must conform to Connect human readable string specification and have 1-127
    characters. Whitespace must be trimmed first. Must not start with the reserved case insensitive values 'connect:'
    and 'aws:'. Must be unique for the instance using case-insensitive comparison."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for the data table. Must conform to Connect human readable string specification and have
    0-250 characters. Whitespace must be trimmed first."""

    time_zone: str = Field(alias="TimeZone")
    """The IANA timezone identifier to use when resolving time based dynamic values. Required even if no time slices are
    specified."""

    value_lock_level: ValueLockLevelDataTablesRequestOrStr = Field(alias="ValueLockLevel")
    """The data level that concurrent value edits are locked on. One of DATA_TABLE, PRIMARY_VALUE, ATTRIBUTE, VALUE, and
    NONE. NONE is the default if unspecified. This determines how concurrent edits are handled when multiple users
    attempt to modify values simultaneously."""

    status: Literal["PUBLISHED"] = Field(default="PUBLISHED", alias="Status")
    """The status of the data table. One of PUBLISHED or SAVED. Required parameter that determines the initial state of
    the table."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Key value pairs for attribute based access control (TBAC or ABAC). Optional tags to apply to the data table for
    organization and access control purposes."""


class DataTablesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    time_zone: str
    value_lock_level: ValueLockLevelDataTablesRequestOrStr
    status: Literal["PUBLISHED"]
    tags: NotRequired[dict[str, str]]
