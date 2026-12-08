from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .primary_value import PrimaryValue, PrimaryValueDict


class BatchUpdateDataTableValueSuccessResult(SdkBaseModel):
    primary_values: list[PrimaryValue] = Field(alias="PrimaryValues")
    """The result's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The result's attribute name."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class BatchUpdateDataTableValueSuccessResultDict(TypedDict):
    primary_values: list[PrimaryValueDict]
    attribute_name: str
    lock_version: DataTableLockVersionDict
