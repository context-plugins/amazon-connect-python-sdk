from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_workflows_item import ListWorkflowsItem, ListWorkflowsItemDict


class ListWorkflowsResponse(SdkBaseModel):
    items: Optional[list[ListWorkflowsItem]] = Field(default=UNSET, alias="Items")
    """List containing workflow details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListWorkflowsResponseDict(TypedDict):
    items: NotRequired[list[ListWorkflowsItemDict]]
    next_token: NotRequired[str]
