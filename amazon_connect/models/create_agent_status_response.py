from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAgentStatusResponse(SdkBaseModel):
    agent_status_arn: Optional[str] = Field(default=UNSET, alias="AgentStatusARN")
    """The Amazon Resource Name (ARN) of the agent status."""

    agent_status_id: Optional[str] = Field(default=UNSET, alias="AgentStatusId")
    """The identifier of the agent status."""


class CreateAgentStatusResponseDict(TypedDict):
    agent_status_arn: NotRequired[str]
    agent_status_id: NotRequired[str]
