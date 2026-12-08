from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .layout_item import LayoutItem, LayoutItemDict


class ListDomainLayoutsResponse(SdkBaseModel):
    items: Optional[list[LayoutItem]] = Field(default=UNSET, alias="Items")
    """Contains summary information about an EventStream."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Identifies the next page of results to return."""


class ListDomainLayoutsResponseDict(TypedDict):
    items: NotRequired[list[LayoutItemDict]]
    next_token: NotRequired[str]
