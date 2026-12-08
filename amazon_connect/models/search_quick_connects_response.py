from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .quick_connect import QuickConnect, QuickConnectDict


class SearchQuickConnectsResponse(SdkBaseModel):
    quick_connects: Optional[list[QuickConnect]] = Field(default=UNSET, alias="QuickConnects")
    """Information about the quick connects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of quick connects which matched your search query."""


class SearchQuickConnectsResponseDict(TypedDict):
    quick_connects: NotRequired[list[QuickConnectDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
