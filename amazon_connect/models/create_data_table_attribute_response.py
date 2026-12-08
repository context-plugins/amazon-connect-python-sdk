from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict


class CreateDataTableAttributeResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the created attribute since it also serves as the identifier. This could be different than the
    parameter passed in since it will be trimmed for whitespace."""

    attribute_id: Optional[str] = Field(default=UNSET, alias="AttributeId")
    """The unique identifier assigned to the created attribute."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class CreateDataTableAttributeResponseDict(TypedDict):
    name: str
    attribute_id: NotRequired[str]
    lock_version: DataTableLockVersionDict
