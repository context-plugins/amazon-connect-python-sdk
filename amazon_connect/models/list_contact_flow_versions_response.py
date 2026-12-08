from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_version_summary import ContactFlowVersionSummary, ContactFlowVersionSummaryDict


class ListContactFlowVersionsResponse(SdkBaseModel):
    contact_flow_version_summary_list: Optional[list[ContactFlowVersionSummary]] = Field(
        default=UNSET, alias="ContactFlowVersionSummaryList"
    )
    """A list of flow version summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListContactFlowVersionsResponseDict(TypedDict):
    contact_flow_version_summary_list: NotRequired[list[ContactFlowVersionSummaryDict]]
    next_token: NotRequired[str]
