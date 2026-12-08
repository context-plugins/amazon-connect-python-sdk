from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .view_summary import ViewSummary, ViewSummaryDict


class ListViewsResponse(SdkBaseModel):
    views_summary_list: Optional[list[ViewSummary]] = Field(default=UNSET, alias="ViewsSummaryList")
    """A list of view summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class ListViewsResponseDict(TypedDict):
    views_summary_list: NotRequired[list[ViewSummaryDict]]
    next_token: NotRequired[str]
