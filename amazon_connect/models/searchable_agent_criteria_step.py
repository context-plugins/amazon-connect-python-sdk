from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_type_searchable_agent_criteria_step import MatchTypeSearchableAgentCriteriaStepOrStr


class SearchableAgentCriteriaStep(SdkBaseModel):
    agent_ids: Optional[list[str]] = Field(default=UNSET, alias="AgentIds")
    """The identifiers of agents used in preferred agents matching."""

    match_type: Optional[MatchTypeSearchableAgentCriteriaStepOrStr] = Field(default=UNSET, alias="MatchType")
    """The match type combining multiple agent criteria steps."""


class SearchableAgentCriteriaStepDict(TypedDict):
    agent_ids: NotRequired[list[str]]
    match_type: NotRequired[MatchTypeSearchableAgentCriteriaStepOrStr]
