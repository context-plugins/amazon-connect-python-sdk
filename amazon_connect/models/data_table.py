from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .enums.status_amazon_connect_service_data_tables_api import StatusAmazonConnectServiceDataTablesApiOrStr
from .enums.value_lock_level import ValueLockLevelOrStr


class DataTable(SdkBaseModel):
    name: str = Field(alias="Name")
    """The human-readable name of the data table. Must be unique within the instance and conform to Connect naming
    standards."""

    id: str = Field(alias="Id")
    """The unique identifier for the data table. Does not include version aliases."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) for the data table. Does not include version aliases."""

    time_zone: str = Field(alias="TimeZone")
    """The IANA timezone identifier used when resolving time based dynamic values. Required even if no time slices are
    specified."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description of the data table's purpose and contents."""

    value_lock_level: Optional[ValueLockLevelOrStr] = Field(default=UNSET, alias="ValueLockLevel")
    """The data level that concurrent value edits are locked on. One of DATA_TABLE, PRIMARY_VALUE, ATTRIBUTE, VALUE, and
    NONE. Determines how concurrent edits are handled when multiple users attempt to modify values simultaneously."""

    lock_version: Optional[DataTableLockVersion] = Field(default=UNSET, alias="LockVersion")
    version: Optional[str] = Field(default=UNSET, alias="Version")
    """A unique identifier and alias for customer managed versions (not $LATEST or $SAVED)."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """A description of the customer managed version."""

    status: Optional[StatusAmazonConnectServiceDataTablesApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the data table. One of PUBLISHED or SAVED."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp when the data table was created."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp when the data table or any of its properties were last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where the data table was last modified, used for region replication."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Key-value pairs for attribute based access control (TBAC or ABAC) and organization."""


class DataTableDict(TypedDict):
    name: str
    id: str
    arn: str
    time_zone: str
    description: NotRequired[str]
    value_lock_level: NotRequired[ValueLockLevelOrStr]
    lock_version: NotRequired[DataTableLockVersionDict]
    version: NotRequired[str]
    version_description: NotRequired[str]
    status: NotRequired[StatusAmazonConnectServiceDataTablesApiOrStr]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: RFC3339DateTime
    last_modified_region: NotRequired[str]
    tags: NotRequired[dict[str, str]]
