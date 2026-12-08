from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ai_agent_info import AiAgentInfo, AiAgentInfoDict


class WisdomInfo(SdkBaseModel):
    session_arn: Optional[str] = Field(default=UNSET, alias="SessionArn")
    """The Amazon Resource Name (ARN) of the Wisdom session."""

    ai_agents: Optional[list[AiAgentInfo]] = Field(default=UNSET, alias="AiAgents")
    """The array of AI agents involved in the contact."""


class WisdomInfoDict(TypedDict):
    session_arn: NotRequired[str]
    ai_agents: NotRequired[list[AiAgentInfoDict]]
