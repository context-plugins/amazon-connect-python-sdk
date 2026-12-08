from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_agent_status_summary import TypeAgentStatusSummaryOrStr


class AgentStatusSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier for an agent status."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) for the agent status."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the agent status."""

    type_: Optional[TypeAgentStatusSummaryOrStr] = Field(default=UNSET, alias="Type")
    """The type of the agent status."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class AgentStatusSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeAgentStatusSummaryOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
