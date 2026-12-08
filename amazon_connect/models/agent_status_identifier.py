from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentStatusIdentifier(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the agent status."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the agent status."""


class AgentStatusIdentifierDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
