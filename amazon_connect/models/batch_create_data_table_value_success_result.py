from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .primary_value import PrimaryValue, PrimaryValueDict


class BatchCreateDataTableValueSuccessResult(SdkBaseModel):
    primary_values: list[PrimaryValue] = Field(alias="PrimaryValues")
    """The result's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The result's attribute name."""

    record_id: str = Field(alias="RecordId")
    """The result's record ID."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class BatchCreateDataTableValueSuccessResultDict(TypedDict):
    primary_values: list[PrimaryValueDict]
    attribute_name: str
    record_id: str
    lock_version: DataTableLockVersionDict
