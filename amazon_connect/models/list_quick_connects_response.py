from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .quick_connect_summary import QuickConnectSummary, QuickConnectSummaryDict


class ListQuickConnectsResponse(SdkBaseModel):
    quick_connect_summary_list: Optional[list[QuickConnectSummary]] = Field(
        default=UNSET, alias="QuickConnectSummaryList"
    )
    """Information about the quick connects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListQuickConnectsResponseDict(TypedDict):
    quick_connect_summary_list: NotRequired[list[QuickConnectSummaryDict]]
    next_token: NotRequired[str]
