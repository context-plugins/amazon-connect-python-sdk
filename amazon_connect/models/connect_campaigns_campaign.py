from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dialer_config import DialerConfig, DialerConfigDict
from .outbound_call_config import OutboundCallConfig, OutboundCallConfigDict


class ConnectCampaignsCampaign(SdkBaseModel):
    id: str
    arn: str
    name: str
    connect_instance_id: str = Field(alias="connectInstanceId")
    dialer_config: DialerConfig = Field(alias="dialerConfig")
    """Exactly one member is set."""

    outbound_call_config: OutboundCallConfig = Field(alias="outboundCallConfig")
    tags: Optional[dict[str, str]] = UNSET


class ConnectCampaignsCampaignDict(TypedDict):
    id: str
    arn: str
    name: str
    connect_instance_id: str
    dialer_config: DialerConfigDict
    outbound_call_config: OutboundCallConfigDict
    tags: NotRequired[dict[str, str]]
