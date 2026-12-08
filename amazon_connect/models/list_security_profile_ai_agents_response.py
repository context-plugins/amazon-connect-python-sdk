from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ai_agent import AiAgent, AiAgentDict


class ListSecurityProfileAiAgentsResponse(SdkBaseModel):
    allowed_ai_agents: Optional[list[AiAgent]] = Field(default=UNSET, alias="AllowedAIAgents")
    """A list of the allowed AI agents and their types."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ListSecurityProfileAiAgentsResponseDict(TypedDict):
    allowed_ai_agents: NotRequired[list[AiAgentDict]]
    next_token: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
