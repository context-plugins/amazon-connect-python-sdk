from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_search_criteria import DataTableSearchCriteria, DataTableSearchCriteriaDict
from .data_table_search_filter import DataTableSearchFilter, DataTableSearchFilterDict


class SearchDataTablesRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The unique identifier for the Amazon Connect instance to search within."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of data tables to return in one page of results."""

    search_filter: Optional[DataTableSearchFilter] = Field(default=UNSET, alias="SearchFilter")
    search_criteria: Optional[DataTableSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")


class SearchDataTablesRequestDict(TypedDict):
    instance_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_filter: NotRequired[DataTableSearchFilterDict]
    search_criteria: NotRequired[DataTableSearchCriteriaDict]
