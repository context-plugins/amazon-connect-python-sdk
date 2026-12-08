from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_item_type_filter import RelatedItemTypeFilter, RelatedItemTypeFilterDict
from .search_all_related_items_sort import SearchAllRelatedItemsSort, SearchAllRelatedItemsSortDict


class DomainsRelatedItemsSearchRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    filters: Optional[list[RelatedItemTypeFilter]] = UNSET
    """The list of types of related items and their parameters to use for filtering. The filters work as an OR
    condition: caller gets back related items that match any of the specified filter types."""

    sorts: Optional[list[SearchAllRelatedItemsSort]] = UNSET
    """A structured set of sort terms to specify the order in which related items should be returned. Supports sorting
    by association time or case ID. The sorts work in the order specified: first sort term takes precedence over
    subsequent terms."""


class DomainsRelatedItemsSearchRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[RelatedItemTypeFilterDict]]
    sorts: NotRequired[list[SearchAllRelatedItemsSortDict]]
