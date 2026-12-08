from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsersStatusRequest(SdkBaseModel):
    agent_status_id: str = Field(alias="AgentStatusId")
    """The identifier of the agent status."""


class UsersStatusRequestDict(TypedDict):
    agent_status_id: str
