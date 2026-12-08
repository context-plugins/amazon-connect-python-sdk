from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AiAgentInput(SdkBaseModel):
    ai_agent_id: str = Field(alias="AiAgentId")
    """The identifier of the AI agent that participates in the contact."""


class AiAgentInputDict(TypedDict):
    ai_agent_id: str
