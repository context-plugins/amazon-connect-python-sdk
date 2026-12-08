from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table import DataTable, DataTableDict


class DescribeDataTableResponse(SdkBaseModel):
    data_table: DataTable = Field(alias="DataTable")


class DescribeDataTableResponseDict(TypedDict):
    data_table: DataTableDict
