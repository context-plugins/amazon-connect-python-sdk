from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_agent_status_request import StateAgentStatusRequestOrStr


class AgentStatusRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the status."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the status."""

    state: StateAgentStatusRequestOrStr = Field(alias="State")
    """The state of the status."""

    display_order: Optional[int] = Field(default=UNSET, alias="DisplayOrder")
    """The display order of the status."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class AgentStatusRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    state: StateAgentStatusRequestOrStr
    display_order: NotRequired[int]
    tags: NotRequired[dict[str, str]]
