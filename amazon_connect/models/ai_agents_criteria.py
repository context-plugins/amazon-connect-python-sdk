from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ai_agent_search_criteria import AiAgentSearchCriteria, AiAgentSearchCriteriaDict


class AiAgentsCriteria(SdkBaseModel):
    criteria: Optional[list[AiAgentSearchCriteria]] = Field(default=UNSET, alias="Criteria")
    """The list of criteria based on AI Agent metadata."""


class AiAgentsCriteriaDict(TypedDict):
    criteria: NotRequired[list[AiAgentSearchCriteriaDict]]
