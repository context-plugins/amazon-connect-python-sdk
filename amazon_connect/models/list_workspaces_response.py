from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_summary import WorkspaceSummary, WorkspaceSummaryDict


class ListWorkspacesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    workspace_summary_list: list[WorkspaceSummary] = Field(alias="WorkspaceSummaryList")
    """A summary list of workspaces."""


class ListWorkspacesResponseDict(TypedDict):
    next_token: NotRequired[str]
    workspace_summary_list: list[WorkspaceSummaryDict]
