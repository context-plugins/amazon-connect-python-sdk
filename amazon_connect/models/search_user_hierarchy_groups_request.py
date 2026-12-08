from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_hierarchy_group_search_criteria import UserHierarchyGroupSearchCriteria, UserHierarchyGroupSearchCriteriaDict
from .user_hierarchy_group_search_filter import UserHierarchyGroupSearchFilter, UserHierarchyGroupSearchFilterDict


class SearchUserHierarchyGroupsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    search_filter: Optional[UserHierarchyGroupSearchFilter] = Field(default=UNSET, alias="SearchFilter")
    search_criteria: Optional[UserHierarchyGroupSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")


class SearchUserHierarchyGroupsRequestDict(TypedDict):
    instance_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_filter: NotRequired[UserHierarchyGroupSearchFilterDict]
    search_criteria: NotRequired[UserHierarchyGroupSearchCriteriaDict]
