from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .primary_value import PrimaryValue, PrimaryValueDict


class DataTableDeleteValueIdentifier(SdkBaseModel):
    primary_values: Optional[list[PrimaryValue]] = Field(default=UNSET, alias="PrimaryValues")
    """The identifier's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The identifier's attribute name."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class DataTableDeleteValueIdentifierDict(TypedDict):
    primary_values: NotRequired[list[PrimaryValueDict]]
    attribute_name: str
    lock_version: DataTableLockVersionDict
