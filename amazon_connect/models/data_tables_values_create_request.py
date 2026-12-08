from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_value import DataTableValue, DataTableValueDict


class DataTablesValuesCreateRequest(SdkBaseModel):
    values: list[DataTableValue] = Field(alias="Values")
    """A list of values to create. Each value must specify the attribute name and optionally primary values if the table
    has primary attributes."""


class DataTablesValuesCreateRequestDict(TypedDict):
    values: list[DataTableValueDict]
