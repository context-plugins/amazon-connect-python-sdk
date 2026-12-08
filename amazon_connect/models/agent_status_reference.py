from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AgentStatusReference(SdkBaseModel):
    status_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusStartTimestamp")
    """The start timestamp of the agent's status."""

    status_arn: Optional[str] = Field(default=UNSET, alias="StatusArn")
    """The Amazon Resource Name (ARN) of the agent's status."""

    status_name: Optional[str] = Field(default=UNSET, alias="StatusName")
    """The name of the agent status."""


class AgentStatusReferenceDict(TypedDict):
    status_start_timestamp: NotRequired[RFC3339DateTime]
    status_arn: NotRequired[str]
    status_name: NotRequired[str]
