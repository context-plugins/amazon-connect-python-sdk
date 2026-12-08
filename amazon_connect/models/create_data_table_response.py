from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict


class CreateDataTableResponse(SdkBaseModel):
    id: str = Field(alias="Id")
    """The unique identifier for the created data table. Does not include the version alias."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) for the created data table. Does not include the version alias."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class CreateDataTableResponseDict(TypedDict):
    id: str
    arn: str
    lock_version: DataTableLockVersionDict
