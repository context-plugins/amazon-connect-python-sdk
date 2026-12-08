from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_search_summary import ContactSearchSummary, ContactSearchSummaryDict


class SearchContactsResponse(SdkBaseModel):
    contacts: list[ContactSearchSummary] = Field(alias="Contacts")
    """Information about the contacts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    total_count: Optional[int] = Field(default=UNSET, alias="TotalCount")
    """The total number of contacts which matched your search query."""


class SearchContactsResponseDict(TypedDict):
    contacts: list[ContactSearchSummaryDict]
    next_token: NotRequired[str]
    total_count: NotRequired[int]
