from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_status import AgentStatus, AgentStatusDict


class DescribeAgentStatusResponse(SdkBaseModel):
    agent_status: Optional[AgentStatus] = Field(default=UNSET, alias="AgentStatus")


class DescribeAgentStatusResponseDict(TypedDict):
    agent_status: NotRequired[AgentStatusDict]
