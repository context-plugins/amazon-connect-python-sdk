from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_alias_summary import ContactFlowAliasSummary, ContactFlowAliasSummaryDict


class ListContactFlowAliasesResponse(SdkBaseModel):
    contact_flow_alias_summary_list: Optional[list[ContactFlowAliasSummary]] = Field(
        default=UNSET, alias="ContactFlowAliasSummaryList"
    )
    """Information about the flow aliases."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListContactFlowAliasesResponseDict(TypedDict):
    contact_flow_alias_summary_list: NotRequired[list[ContactFlowAliasSummaryDict]]
    next_token: NotRequired[str]
