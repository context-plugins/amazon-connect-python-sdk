from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_status_summary import AgentStatusSummary, AgentStatusSummaryDict


class ListAgentStatusResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    agent_status_summary_list: Optional[list[AgentStatusSummary]] = Field(default=UNSET, alias="AgentStatusSummaryList")
    """A summary of agent statuses."""


class ListAgentStatusResponseDict(TypedDict):
    next_token: NotRequired[str]
    agent_status_summary_list: NotRequired[list[AgentStatusSummaryDict]]
