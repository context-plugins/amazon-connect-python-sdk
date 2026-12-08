from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_group_summary import HierarchyGroupSummary, HierarchyGroupSummaryDict


class ListUserHierarchyGroupsResponse(SdkBaseModel):
    user_hierarchy_group_summary_list: Optional[list[HierarchyGroupSummary]] = Field(
        default=UNSET, alias="UserHierarchyGroupSummaryList"
    )
    """Information about the hierarchy groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListUserHierarchyGroupsResponseDict(TypedDict):
    user_hierarchy_group_summary_list: NotRequired[list[HierarchyGroupSummaryDict]]
    next_token: NotRequired[str]
