from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_summary import ReferenceSummary, ReferenceSummaryDict


class ListContactReferencesResponse(SdkBaseModel):
    reference_summary_list: Optional[list[ReferenceSummary]] = Field(default=UNSET, alias="ReferenceSummaryList")
    """Information about the flows."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results. This is always returned as null
    in the response."""


class ListContactReferencesResponseDict(TypedDict):
    reference_summary_list: NotRequired[list[ReferenceSummaryDict]]
    next_token: NotRequired[str]
