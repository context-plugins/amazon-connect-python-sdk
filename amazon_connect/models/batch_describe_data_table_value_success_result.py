from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .primary_value_response import PrimaryValueResponse, PrimaryValueResponseDict


class BatchDescribeDataTableValueSuccessResult(SdkBaseModel):
    record_id: str = Field(alias="RecordId")
    """The result's record ID."""

    attribute_id: str = Field(alias="AttributeId")
    """The result's attribute ID."""

    primary_values: list[PrimaryValueResponse] = Field(alias="PrimaryValues")
    """The result's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The result's attribute name."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The result's value."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The result's last modified time."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The result's last modified region."""


class BatchDescribeDataTableValueSuccessResultDict(TypedDict):
    record_id: str
    attribute_id: str
    primary_values: list[PrimaryValueResponseDict]
    attribute_name: str
    value: NotRequired[str]
    lock_version: DataTableLockVersionDict
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
