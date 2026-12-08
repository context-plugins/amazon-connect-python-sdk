from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_contacts_time_range import SearchContactsTimeRange, SearchContactsTimeRangeDict
from .search_criteria import SearchCriteria, SearchCriteriaDict
from .sort import Sort, SortDict


class SearchContactsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN) of
    the instance."""

    time_range: SearchContactsTimeRange = Field(alias="TimeRange")
    search_criteria: Optional[SearchCriteria] = Field(default=UNSET, alias="SearchCriteria")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    sort: Optional[Sort] = Field(default=UNSET, alias="Sort")


class SearchContactsRequestDict(TypedDict):
    instance_id: str
    time_range: SearchContactsTimeRangeDict
    search_criteria: NotRequired[SearchCriteriaDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sort: NotRequired[SortDict]
