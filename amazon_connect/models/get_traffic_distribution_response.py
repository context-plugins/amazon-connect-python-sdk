from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .agent_config import AgentConfig, AgentConfigDict
from .sign_in_config import SignInConfig, SignInConfigDict
from .telephony_config import TelephonyConfig, TelephonyConfigDict


class GetTrafficDistributionResponse(SdkBaseModel):
    telephony_config: Optional[TelephonyConfig] = Field(default=UNSET, alias="TelephonyConfig")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the traffic distribution group. This can be the ID or the ARN if the API is being called in the
    Region where the traffic distribution group was created. The ARN must be provided if the call is from the replicated
    Region."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the traffic distribution group."""

    sign_in_config: Optional[SignInConfig] = Field(default=UNSET, alias="SignInConfig")
    agent_config: Optional[AgentConfig] = Field(default=UNSET, alias="AgentConfig")
    last_failover_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastFailoverTime")
    """The timestamp of the most recent failover for the traffic distribution group. This value is updated each time
    UpdateTrafficDistribution is called to change the traffic distribution."""


class GetTrafficDistributionResponseDict(TypedDict):
    telephony_config: NotRequired[TelephonyConfigDict]
    id: NotRequired[str]
    arn: NotRequired[str]
    sign_in_config: NotRequired[SignInConfigDict]
    agent_config: NotRequired[AgentConfigDict]
    last_failover_time: NotRequired[RFC3339DateTime]
