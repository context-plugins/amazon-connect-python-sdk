from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_page import WorkspacePage, WorkspacePageDict


class ListWorkspacePagesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    workspace_page_list: list[WorkspacePage] = Field(alias="WorkspacePageList")
    """A list of page configurations in the workspace."""


class ListWorkspacePagesResponseDict(TypedDict):
    next_token: NotRequired[str]
    workspace_page_list: list[WorkspacePageDict]
