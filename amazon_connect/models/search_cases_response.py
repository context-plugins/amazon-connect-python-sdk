from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_cases_response_item import SearchCasesResponseItem, SearchCasesResponseItemDict


class SearchCasesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""

    cases: list[SearchCasesResponseItem]
    """A list of case documents where each case contains the properties CaseId and Fields where each field is a complex
    union structure."""

    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")
    """The total number of cases that matched the search criteria."""


class SearchCasesResponseDict(TypedDict):
    next_token: NotRequired[str]
    cases: list[SearchCasesResponseItemDict]
    total_count: NotRequired[int]
