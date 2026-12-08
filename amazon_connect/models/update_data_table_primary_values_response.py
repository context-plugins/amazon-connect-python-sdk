from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict


class UpdateDataTablePrimaryValuesResponse(SdkBaseModel):
    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class UpdateDataTablePrimaryValuesResponseDict(TypedDict):
    lock_version: DataTableLockVersionDict
