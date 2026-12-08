from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_amazon_connect_service_operations_api import (
    DataTableAmazonConnectServiceOperationsApi,
    DataTableAmazonConnectServiceOperationsApiDict,
)


class SearchDataTablesResponse(SdkBaseModel):
    data_tables: Optional[list[DataTableAmazonConnectServiceOperationsApi]] = Field(default=UNSET, alias="DataTables")
    """An array of data tables matching the search criteria with the same structure as DescribeTable except Version,
    VersionDescription, and LockVersion are omitted."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The approximate number of data tables that matched the search criteria."""


class SearchDataTablesResponseDict(TypedDict):
    data_tables: NotRequired[list[DataTableAmazonConnectServiceOperationsApiDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
