from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_group import HierarchyGroup, HierarchyGroupDict


class SearchUserHierarchyGroupsResponse(SdkBaseModel):
    user_hierarchy_groups: Optional[list[HierarchyGroup]] = Field(default=UNSET, alias="UserHierarchyGroups")
    """Information about the userHierarchyGroups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of userHierarchyGroups which matched your search query."""


class SearchUserHierarchyGroupsResponseDict(TypedDict):
    user_hierarchy_groups: NotRequired[list[HierarchyGroupDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
