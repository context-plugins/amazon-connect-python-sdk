from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_summary import ContactFlowSummary, ContactFlowSummaryDict


class ListContactFlowsResponse(SdkBaseModel):
    contact_flow_summary_list: Optional[list[ContactFlowSummary]] = Field(default=UNSET, alias="ContactFlowSummaryList")
    """Information about the flows."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListContactFlowsResponseDict(TypedDict):
    contact_flow_summary_list: NotRequired[list[ContactFlowSummaryDict]]
    next_token: NotRequired[str]
