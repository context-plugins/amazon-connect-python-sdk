from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr


class AgentStatusRequestUpdateAgentStatus(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the agent status."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the agent status."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of the agent status."""

    display_order: Optional[int] = Field(default=UNSET, alias="DisplayOrder")
    """The display order of the agent status."""

    reset_order_number: Optional[bool] = Field(default=UNSET, alias="ResetOrderNumber")
    """A number indicating the reset order of the agent status."""


class AgentStatusRequestUpdateAgentStatusDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[StateOrStr]
    display_order: NotRequired[int]
    reset_order_number: NotRequired[bool]
