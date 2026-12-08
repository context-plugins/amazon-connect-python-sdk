from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .enums.value_type_data_table_value_summary import ValueTypeDataTableValueSummaryOrStr
from .primary_value_response import PrimaryValueResponse, PrimaryValueResponseDict


class DataTableValueSummary(SdkBaseModel):
    record_id: Optional[str] = Field(default=UNSET, alias="RecordId")
    """The summary's record ID."""

    attribute_id: Optional[str] = Field(default=UNSET, alias="AttributeId")
    """The summary's attribute ID."""

    primary_values: list[PrimaryValueResponse] = Field(alias="PrimaryValues")
    """The summary's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The summary's attribute name."""

    value_type: ValueTypeDataTableValueSummaryOrStr = Field(alias="ValueType")
    """The summary's value type."""

    value: str = Field(alias="Value")
    """The summary's value."""

    lock_version: Optional[DataTableLockVersion] = Field(default=UNSET, alias="LockVersion")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The summary's last modified time."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The summary's last modified region."""


class DataTableValueSummaryDict(TypedDict):
    record_id: NotRequired[str]
    attribute_id: NotRequired[str]
    primary_values: list[PrimaryValueResponseDict]
    attribute_name: str
    value_type: ValueTypeDataTableValueSummaryOrStr
    value: str
    lock_version: NotRequired[DataTableLockVersionDict]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
