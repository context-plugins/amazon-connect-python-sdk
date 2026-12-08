from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_filter import CaseFilter, CaseFilterDict
from .cases_sort import CasesSort, CasesSortDict
from .field_identifier import FieldIdentifier, FieldIdentifierDict


class DomainsCasesSearchRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of cases to return. When no value is provided, 25 is the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    search_term: Optional[str] = Field(default=UNSET, alias="searchTerm")
    """A word or phrase used to perform a quick search."""

    filter: Optional[CaseFilter] = UNSET
    """Exactly one member is set."""

    sorts: Optional[list[CasesSort]] = UNSET
    """A list of sorts where each sort specifies a field and their sort order to be applied to the results."""

    fields: Optional[list[FieldIdentifier]] = UNSET
    """The list of field identifiers to be returned as part of the response."""


class DomainsCasesSearchRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    search_term: NotRequired[str]
    filter: NotRequired[CaseFilterDict]
    sorts: NotRequired[list[CasesSortDict]]
    fields: NotRequired[list[FieldIdentifierDict]]
