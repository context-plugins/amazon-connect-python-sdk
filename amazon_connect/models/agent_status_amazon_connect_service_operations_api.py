from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr
from .enums.type_agent_status import TypeAgentStatusOrStr


class AgentStatusAmazonConnectServiceOperationsApi(SdkBaseModel):
    agent_status_arn: Optional[str] = Field(default=UNSET, alias="AgentStatusARN")
    """The Amazon Resource Name (ARN) of the agent status."""

    agent_status_id: Optional[str] = Field(default=UNSET, alias="AgentStatusId")
    """The identifier of the agent status."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the agent status."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the agent status."""

    type_: Optional[TypeAgentStatusOrStr] = Field(default=UNSET, alias="Type")
    """The type of agent status."""

    display_order: Optional[int] = Field(default=UNSET, alias="DisplayOrder")
    """The display order of the agent status."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of the agent status."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class AgentStatusAmazonConnectServiceOperationsApiDict(TypedDict):
    agent_status_arn: NotRequired[str]
    agent_status_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeAgentStatusOrStr]
    display_order: NotRequired[int]
    state: NotRequired[StateOrStr]
    tags: NotRequired[dict[str, str]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
