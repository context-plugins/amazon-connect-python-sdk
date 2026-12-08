from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataTableLockVersion(SdkBaseModel):
    data_table: Optional[str] = Field(default=UNSET, alias="DataTable")
    """The lock version for the data table itself. Used for optimistic locking and table versioning. Changes with each
    update to the table's metadata or structure."""

    attribute: Optional[str] = Field(default=UNSET, alias="Attribute")
    """The lock version for a specific attribute. When the ValueLockLevel is ATTRIBUTE, this version changes when any
    value for the attribute changes. For other lock levels, it only changes when the attribute's properties are directly
    updated."""

    primary_values: Optional[str] = Field(default=UNSET, alias="PrimaryValues")
    """The lock version for a specific set of primary values (record). This includes the default record even if the
    table does not have any primary attributes. Used for record-level locking."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The lock version for a specific value. Changes each time the individual value is modified. Used for the
    finest-grained locking control."""


class DataTableLockVersionDict(TypedDict):
    data_table: NotRequired[str]
    attribute: NotRequired[str]
    primary_values: NotRequired[str]
    value: NotRequired[str]
