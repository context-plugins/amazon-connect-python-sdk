from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_item_type_filter import RelatedItemTypeFilter, RelatedItemTypeFilterDict


class DomainsCasesRelatedItemsSearchRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    filters: Optional[list[RelatedItemTypeFilter]] = UNSET
    """The list of types of related items and their parameters to use for filtering."""


class DomainsCasesRelatedItemsSearchRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[RelatedItemTypeFilterDict]]
