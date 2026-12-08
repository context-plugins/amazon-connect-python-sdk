from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_module_summary import ContactFlowModuleSummary, ContactFlowModuleSummaryDict


class ListContactFlowModulesResponse(SdkBaseModel):
    contact_flow_modules_summary_list: Optional[list[ContactFlowModuleSummary]] = Field(
        default=UNSET, alias="ContactFlowModulesSummaryList"
    )
    """Information about the flow module."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListContactFlowModulesResponseDict(TypedDict):
    contact_flow_modules_summary_list: NotRequired[list[ContactFlowModuleSummaryDict]]
    next_token: NotRequired[str]
