from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ai_use_case_contact_search_summary_ai_agent_info import AiUseCaseContactSearchSummaryAiAgentInfoOrStr


class ContactSearchSummaryAiAgentInfo(SdkBaseModel):
    ai_agent_version_id: Optional[str] = Field(default=UNSET, alias="AiAgentVersionId")
    """The unique identifier that specifies both the AI agent ID and its version number that was involved in the
    contact."""

    ai_agent_escalated: Optional[bool] = Field(default=UNSET, alias="AiAgentEscalated")
    """A boolean flag indicating whether the contact initially handled by this AI agent was escalated to a human
    agent."""

    ai_use_case: Optional[AiUseCaseContactSearchSummaryAiAgentInfoOrStr] = Field(default=UNSET, alias="AiUseCase")
    """The use case or scenario for which the AI agent is involved in the contact. Valid values are AgentAssistance and
    SelfService."""


class ContactSearchSummaryAiAgentInfoDict(TypedDict):
    ai_agent_version_id: NotRequired[str]
    ai_agent_escalated: NotRequired[bool]
    ai_use_case: NotRequired[AiUseCaseContactSearchSummaryAiAgentInfoOrStr]
