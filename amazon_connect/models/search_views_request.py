from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .view_search_criteria import ViewSearchCriteria, ViewSearchCriteriaDict
from .view_search_filter import ViewSearchFilter, ViewSearchFilterDict


class SearchViewsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon Resource Name (ARN) of
    the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    search_filter: Optional[ViewSearchFilter] = Field(default=UNSET, alias="SearchFilter")
    search_criteria: Optional[ViewSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")


class SearchViewsRequestDict(TypedDict):
    instance_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_filter: NotRequired[ViewSearchFilterDict]
    search_criteria: NotRequired[ViewSearchCriteriaDict]
