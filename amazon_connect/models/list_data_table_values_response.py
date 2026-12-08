from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_value_summary import DataTableValueSummary, DataTableValueSummaryDict


class ListDataTableValuesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    values: list[DataTableValueSummary] = Field(alias="Values")
    """A list of data table values with their associated metadata, lock versions, and modification details."""


class ListDataTableValuesResponseDict(TypedDict):
    next_token: NotRequired[str]
    values: list[DataTableValueSummaryDict]
