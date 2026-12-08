from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .enums.value_type import ValueTypeOrStr
from .validation import Validation, ValidationDict


class DataTableAttribute(SdkBaseModel):
    attribute_id: Optional[str] = Field(default=UNSET, alias="AttributeId")
    """The unique identifier for the attribute within the data table."""

    name: str = Field(alias="Name")
    """The human-readable name of the attribute. Must be unique within the data table and conform to Connect naming
    standards."""

    value_type: ValueTypeOrStr = Field(alias="ValueType")
    """The type of value allowed for this attribute. Must be one of TEXT, TEXT_LIST, NUMBER, NUMBER_LIST, or BOOLEAN.
    Determines how values are validated and processed."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description explaining the purpose and usage of this attribute."""

    data_table_id: Optional[str] = Field(default=UNSET, alias="DataTableId")
    """The unique identifier of the data table that contains this attribute."""

    data_table_arn: Optional[str] = Field(default=UNSET, alias="DataTableArn")
    """The Amazon Resource Name (ARN) of the data table that contains this attribute."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Boolean indicating whether this attribute is used as a primary key for record identification. Primary attributes
    must have unique value combinations and cannot contain expressions."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version identifier for this attribute, used for versioning and change tracking."""

    lock_version: Optional[DataTableLockVersion] = Field(default=UNSET, alias="LockVersion")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this attribute was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this attribute was last modified, used for region replication."""

    validation: Optional[Validation] = Field(default=UNSET, alias="Validation")


class DataTableAttributeDict(TypedDict):
    attribute_id: NotRequired[str]
    name: str
    value_type: ValueTypeOrStr
    description: NotRequired[str]
    data_table_id: NotRequired[str]
    data_table_arn: NotRequired[str]
    primary: NotRequired[bool]
    version: NotRequired[str]
    lock_version: NotRequired[DataTableLockVersionDict]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    validation: NotRequired[ValidationDict]
