from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_value_identifier import DataTableValueIdentifier, DataTableValueIdentifierDict


class DataTablesValuesDescribeRequest(SdkBaseModel):
    values: list[DataTableValueIdentifier] = Field(alias="Values")
    """A list of value identifiers to retrieve, each specifying primary values and attribute names."""


class DataTablesValuesDescribeRequestDict(TypedDict):
    values: list[DataTableValueIdentifierDict]
