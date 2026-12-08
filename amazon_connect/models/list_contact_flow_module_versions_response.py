from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_module_version_summary import ContactFlowModuleVersionSummary, ContactFlowModuleVersionSummaryDict


class ListContactFlowModuleVersionsResponse(SdkBaseModel):
    contact_flow_module_version_summary_list: Optional[list[ContactFlowModuleVersionSummary]] = Field(
        default=UNSET, alias="ContactFlowModuleVersionSummaryList"
    )
    """Information about the flow module versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListContactFlowModuleVersionsResponseDict(TypedDict):
    contact_flow_module_version_summary_list: NotRequired[list[ContactFlowModuleVersionSummaryDict]]
    next_token: NotRequired[str]
