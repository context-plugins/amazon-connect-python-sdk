from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_all_related_items_response_item import (
    SearchAllRelatedItemsResponseItem,
    SearchAllRelatedItemsResponseItemDict,
)


class SearchAllRelatedItemsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""

    related_items: list[SearchAllRelatedItemsResponseItem] = Field(alias="relatedItems")
    """A list of items related to a case."""


class SearchAllRelatedItemsResponseDict(TypedDict):
    next_token: NotRequired[str]
    related_items: list[SearchAllRelatedItemsResponseItemDict]
