from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContactSearchSummaryAgentInfo(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the agent who accepted the contact."""

    connected_to_agent_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ConnectedToAgentTimestamp")
    """The timestamp when the contact was connected to the agent."""


class ContactSearchSummaryAgentInfoDict(TypedDict):
    id: NotRequired[str]
    connected_to_agent_timestamp: NotRequired[RFC3339DateTime]
