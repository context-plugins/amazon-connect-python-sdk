from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .layout_summary import LayoutSummary, LayoutSummaryDict


class ListLayoutsResponse(SdkBaseModel):
    layouts: list[LayoutSummary]
    """The layouts for the domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""


class ListLayoutsResponseDict(TypedDict):
    layouts: list[LayoutSummaryDict]
    next_token: NotRequired[str]
