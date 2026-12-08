from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_first import AgentFirst, AgentFirstDict


class OutboundStrategyConfig(SdkBaseModel):
    agent_first: Optional[AgentFirst] = Field(default=UNSET, alias="AgentFirst")


class OutboundStrategyConfigDict(TypedDict):
    agent_first: NotRequired[AgentFirstDict]
