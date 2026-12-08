from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_association_summary import FlowAssociationSummary, FlowAssociationSummaryDict


class ListFlowAssociationsResponse(SdkBaseModel):
    flow_association_summary_list: Optional[list[FlowAssociationSummary]] = Field(
        default=UNSET, alias="FlowAssociationSummaryList"
    )
    """Summary of flow associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListFlowAssociationsResponseDict(TypedDict):
    flow_association_summary_list: NotRequired[list[FlowAssociationSummaryDict]]
    next_token: NotRequired[str]
