from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_status_amazon_connect_service_operations_api import (
    AgentStatusAmazonConnectServiceOperationsApi,
    AgentStatusAmazonConnectServiceOperationsApiDict,
)


class SearchAgentStatusesResponse(SdkBaseModel):
    agent_statuses: Optional[list[AgentStatusAmazonConnectServiceOperationsApi]] = Field(
        default=UNSET, alias="AgentStatuses"
    )
    """The search criteria to be used to return agent statuses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of agent statuses which matched your search query."""


class SearchAgentStatusesResponseDict(TypedDict):
    agent_statuses: NotRequired[list[AgentStatusAmazonConnectServiceOperationsApiDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
