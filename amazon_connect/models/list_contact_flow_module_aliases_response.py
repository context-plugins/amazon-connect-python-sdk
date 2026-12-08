from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_module_alias_summary import ContactFlowModuleAliasSummary, ContactFlowModuleAliasSummaryDict


class ListContactFlowModuleAliasesResponse(SdkBaseModel):
    contact_flow_module_alias_summary_list: Optional[list[ContactFlowModuleAliasSummary]] = Field(
        default=UNSET, alias="ContactFlowModuleAliasSummaryList"
    )
    """Information about the flow module aliases."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListContactFlowModuleAliasesResponseDict(TypedDict):
    contact_flow_module_alias_summary_list: NotRequired[list[ContactFlowModuleAliasSummaryDict]]
    next_token: NotRequired[str]
