from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .searchable_agent_criteria_step import SearchableAgentCriteriaStep, SearchableAgentCriteriaStepDict


class SearchableRoutingCriteriaStep(SdkBaseModel):
    agent_criteria: Optional[SearchableAgentCriteriaStep] = Field(default=UNSET, alias="AgentCriteria")


class SearchableRoutingCriteriaStepDict(TypedDict):
    agent_criteria: NotRequired[SearchableAgentCriteriaStepDict]
