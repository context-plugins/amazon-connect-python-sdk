from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_summary import DataTableSummary, DataTableSummaryDict


class ListDataTablesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    data_table_summary_list: list[DataTableSummary] = Field(alias="DataTableSummaryList")
    """A list of data table summaries containing basic information about each table including ID, ARN, name, and
    modification details."""


class ListDataTablesResponseDict(TypedDict):
    next_token: NotRequired[str]
    data_table_summary_list: list[DataTableSummaryDict]
