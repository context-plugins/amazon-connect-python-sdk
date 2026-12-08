from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentsCriteria(SdkBaseModel):
    agent_ids: Optional[list[str]] = Field(default=UNSET, alias="AgentIds")
    """An object to specify a list of agents, by user ID."""


class AgentsCriteriaDict(TypedDict):
    agent_ids: NotRequired[list[str]]
