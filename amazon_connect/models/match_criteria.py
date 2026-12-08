from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agents_criteria import AgentsCriteria, AgentsCriteriaDict


class MatchCriteria(SdkBaseModel):
    agents_criteria: Optional[AgentsCriteria] = Field(default=UNSET, alias="AgentsCriteria")


class MatchCriteriaDict(TypedDict):
    agents_criteria: NotRequired[AgentsCriteriaDict]
