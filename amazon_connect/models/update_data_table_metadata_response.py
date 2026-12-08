from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict


class UpdateDataTableMetadataResponse(SdkBaseModel):
    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class UpdateDataTableMetadataResponseDict(TypedDict):
    lock_version: DataTableLockVersionDict
