from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_module_amazon_connect_service_operations_api import (
    ContactFlowModuleAmazonConnectServiceOperationsApi,
    ContactFlowModuleAmazonConnectServiceOperationsApiDict,
)


class SearchContactFlowModulesResponse(SdkBaseModel):
    contact_flow_modules: Optional[list[ContactFlowModuleAmazonConnectServiceOperationsApi]] = Field(
        default=UNSET, alias="ContactFlowModules"
    )
    """The search criteria to be used to return flow modules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of flows which matched your search query."""


class SearchContactFlowModulesResponseDict(TypedDict):
    contact_flow_modules: NotRequired[list[ContactFlowModuleAmazonConnectServiceOperationsApiDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
