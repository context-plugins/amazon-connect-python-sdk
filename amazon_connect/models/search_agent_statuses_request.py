from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_status_search_criteria import AgentStatusSearchCriteria, AgentStatusSearchCriteriaDict
from .agent_status_search_filter import AgentStatusSearchFilter, AgentStatusSearchFilterDict


class SearchAgentStatusesRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    search_filter: Optional[AgentStatusSearchFilter] = Field(default=UNSET, alias="SearchFilter")
    search_criteria: Optional[AgentStatusSearchCriteria] = Field(default=UNSET, alias="SearchCriteria")


class SearchAgentStatusesRequestDict(TypedDict):
    instance_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    search_filter: NotRequired[AgentStatusSearchFilterDict]
    search_criteria: NotRequired[AgentStatusSearchCriteriaDict]
