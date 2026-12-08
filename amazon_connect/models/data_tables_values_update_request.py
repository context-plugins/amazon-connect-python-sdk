from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_value import DataTableValue, DataTableValueDict


class DataTablesValuesUpdateRequest(SdkBaseModel):
    values: list[DataTableValue] = Field(alias="Values")
    """A list of values to update, each including the current lock version to ensure optimistic locking."""


class DataTablesValuesUpdateRequestDict(TypedDict):
    values: list[DataTableValueDict]
