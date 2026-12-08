from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_config import AgentConfig, AgentConfigDict
from .sign_in_config import SignInConfig, SignInConfigDict
from .telephony_config import TelephonyConfig, TelephonyConfigDict


class TrafficDistributionRequest(SdkBaseModel):
    telephony_config: Optional[TelephonyConfig] = Field(default=UNSET, alias="TelephonyConfig")
    sign_in_config: Optional[SignInConfig] = Field(default=UNSET, alias="SignInConfig")
    agent_config: Optional[AgentConfig] = Field(default=UNSET, alias="AgentConfig")


class TrafficDistributionRequestDict(TypedDict):
    telephony_config: NotRequired[TelephonyConfigDict]
    sign_in_config: NotRequired[SignInConfigDict]
    agent_config: NotRequired[AgentConfigDict]
