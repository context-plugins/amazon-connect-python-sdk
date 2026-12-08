from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_association_search_summary import (
    WorkspaceAssociationSearchSummary,
    WorkspaceAssociationSearchSummaryDict,
)


class SearchWorkspaceAssociationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    workspace_associations: Optional[list[WorkspaceAssociationSearchSummary]] = Field(
        default=UNSET, alias="WorkspaceAssociations"
    )
    """A list of workspace associations that match the search criteria."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The approximate total number of workspace associations that match the search criteria."""


class SearchWorkspaceAssociationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    workspace_associations: NotRequired[list[WorkspaceAssociationSearchSummaryDict]]
    approximate_total_count: NotRequired[int]
