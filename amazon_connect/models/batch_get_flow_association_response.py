from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_association_summary import FlowAssociationSummary, FlowAssociationSummaryDict


class BatchGetFlowAssociationResponse(SdkBaseModel):
    flow_association_summary_list: Optional[list[FlowAssociationSummary]] = Field(
        default=UNSET, alias="FlowAssociationSummaryList"
    )
    """Information about flow associations."""


class BatchGetFlowAssociationResponseDict(TypedDict):
    flow_association_summary_list: NotRequired[list[FlowAssociationSummaryDict]]
