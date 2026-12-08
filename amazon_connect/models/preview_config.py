from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class PreviewConfig(SdkBaseModel):
    bandwidth_allocation: float = Field(alias="bandwidthAllocation")
    timeout_config: TimeoutConfig = Field(alias="timeoutConfig")
    agent_actions: Optional[list[str]] = Field(default=UNSET, alias="agentActions")


class PreviewConfigDict(TypedDict):
    bandwidth_allocation: float
    timeout_config: TimeoutConfigDict
    agent_actions: NotRequired[list[str]]
