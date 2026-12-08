from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_search_summary import WorkspaceSearchSummary, WorkspaceSearchSummaryDict


class SearchWorkspacesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    workspaces: Optional[list[WorkspaceSearchSummary]] = Field(default=UNSET, alias="Workspaces")
    """A list of workspaces that match the search criteria."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The approximate total number of workspaces that match the search criteria."""


class SearchWorkspacesResponseDict(TypedDict):
    next_token: NotRequired[str]
    workspaces: NotRequired[list[WorkspaceSearchSummaryDict]]
    approximate_total_count: NotRequired[int]
