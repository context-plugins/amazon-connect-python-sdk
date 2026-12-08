from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SearchAllRelatedItemsSort(SdkBaseModel):
    sort_property: str = Field(alias="sortProperty")
    """Whether related items should be sorted in ascending or descending order."""

    sort_order: str = Field(alias="sortOrder")
    """Whether related items should be sorted by association time or case ID."""


class SearchAllRelatedItemsSortDict(TypedDict):
    sort_property: str
    sort_order: str
