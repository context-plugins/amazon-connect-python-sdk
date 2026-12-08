from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_amazon_connect_service_operations_api import (
    ContactFlowAmazonConnectServiceOperationsApi,
    ContactFlowAmazonConnectServiceOperationsApiDict,
)


class SearchContactFlowsResponse(SdkBaseModel):
    contact_flows: Optional[list[ContactFlowAmazonConnectServiceOperationsApi]] = Field(
        default=UNSET, alias="ContactFlows"
    )
    """Information about the flows."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of flows which matched your search query."""


class SearchContactFlowsResponseDict(TypedDict):
    contact_flows: NotRequired[list[ContactFlowAmazonConnectServiceOperationsApiDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
