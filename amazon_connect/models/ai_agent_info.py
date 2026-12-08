from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ai_use_case import AiUseCaseOrStr


class AiAgentInfo(SdkBaseModel):
    ai_use_case: Optional[AiUseCaseOrStr] = Field(default=UNSET, alias="AiUseCase")
    """The use case or scenario for which the AI agent is involved in the contact"""

    ai_agent_version_id: Optional[str] = Field(default=UNSET, alias="AiAgentVersionId")
    """The unique identifier that specifies both the AI agent ID and its version number that was involved in the
    contact"""

    ai_agent_escalated: Optional[bool] = Field(default=UNSET, alias="AiAgentEscalated")
    """A boolean flag indicating whether the contact initially handled by this AI agent was escalated to a human
    agent."""


class AiAgentInfoDict(TypedDict):
    ai_use_case: NotRequired[AiUseCaseOrStr]
    ai_agent_version_id: NotRequired[str]
    ai_agent_escalated: NotRequired[bool]
