from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .primary_value import PrimaryValue, PrimaryValueDict


class DataTableValue(SdkBaseModel):
    primary_values: Optional[list[PrimaryValue]] = Field(default=UNSET, alias="PrimaryValues")
    """The value's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The value's attribute name."""

    value: str = Field(alias="Value")
    """The value's value."""

    lock_version: Optional[DataTableLockVersion] = Field(default=UNSET, alias="LockVersion")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The value's last modified time."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The value's last modified region."""


class DataTableValueDict(TypedDict):
    primary_values: NotRequired[list[PrimaryValueDict]]
    attribute_name: str
    value: str
    lock_version: NotRequired[DataTableLockVersionDict]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
