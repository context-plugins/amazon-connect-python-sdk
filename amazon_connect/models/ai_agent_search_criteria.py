from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ai_use_case_ai_agent_search_criteria import AiUseCaseAiAgentSearchCriteriaOrStr


class AiAgentSearchCriteria(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """ID of the AI Agent that was involved in the contact."""

    version_number: Optional[int] = Field(default=UNSET, alias="VersionNumber")
    """Version of the AI agent that was involved in the contact. ID is required if VersionNumber is passed."""

    ai_agent_escalated: Optional[bool] = Field(default=UNSET, alias="AiAgentEscalated")
    """A boolean flag indicating whether the contact initially handled by this AI agent was escalated to a human
    agent."""

    ai_use_case: Optional[AiUseCaseAiAgentSearchCriteriaOrStr] = Field(default=UNSET, alias="AiUseCase")
    """The use case or scenario for which the AI agent is involved in the contact."""


class AiAgentSearchCriteriaDict(TypedDict):
    id: NotRequired[str]
    version_number: NotRequired[int]
    ai_agent_escalated: NotRequired[bool]
    ai_use_case: NotRequired[AiUseCaseAiAgentSearchCriteriaOrStr]
