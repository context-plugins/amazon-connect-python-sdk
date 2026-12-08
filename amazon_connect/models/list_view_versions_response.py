from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .view_version_summary import ViewVersionSummary, ViewVersionSummaryDict


class ListViewVersionsResponse(SdkBaseModel):
    view_version_summary_list: Optional[list[ViewVersionSummary]] = Field(default=UNSET, alias="ViewVersionSummaryList")
    """A list of view version summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class ListViewVersionsResponseDict(TypedDict):
    view_version_summary_list: NotRequired[list[ViewVersionSummaryDict]]
    next_token: NotRequired[str]
