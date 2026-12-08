from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_lock_version import DataTableLockVersion, DataTableLockVersionDict
from .primary_value import PrimaryValue, PrimaryValueDict


class DataTablesValuesUpdatePrimaryRequest(SdkBaseModel):
    primary_values: list[PrimaryValue] = Field(alias="PrimaryValues")
    """The current primary values for the record. Required and must include values for all primary attributes. Fails if
    the table has primary attributes and some primary values are omitted."""

    new_primary_values: list[PrimaryValue] = Field(alias="NewPrimaryValues")
    """The new primary values for the record. Required and must include values for all primary attributes. The
    combination must be unique within the table."""

    lock_version: DataTableLockVersion = Field(alias="LockVersion")


class DataTablesValuesUpdatePrimaryRequestDict(TypedDict):
    primary_values: list[PrimaryValueDict]
    new_primary_values: list[PrimaryValueDict]
    lock_version: DataTableLockVersionDict
