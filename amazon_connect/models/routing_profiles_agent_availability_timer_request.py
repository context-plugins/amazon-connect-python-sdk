from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.agent_availability_timer import AgentAvailabilityTimerOrStr


class RoutingProfilesAgentAvailabilityTimerRequest(SdkBaseModel):
    agent_availability_timer: AgentAvailabilityTimerOrStr = Field(alias="AgentAvailabilityTimer")
    """Whether agents with this routing profile will have their routing order calculated based on time since their last
    inbound contact or longest idle time."""


class RoutingProfilesAgentAvailabilityTimerRequestDict(TypedDict):
    agent_availability_timer: AgentAvailabilityTimerOrStr
