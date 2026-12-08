from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict


class UpdateDataTableAttributeResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The trimmed name and identifier for the updated attribute."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class UpdateDataTableAttributeResponseDict(TypedDict):
    name: str
    lock_version: DataTableLockVersionDict
