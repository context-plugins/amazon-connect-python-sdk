from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .telephony_outbound_config import TelephonyOutboundConfig, TelephonyOutboundConfigDict
from .telephony_outbound_mode import TelephonyOutboundMode, TelephonyOutboundModeDict


class TelephonyChannelSubtypeConfig(SdkBaseModel):
    capacity: Optional[float] = UNSET
    connect_queue_id: Optional[str] = Field(default=UNSET, alias="connectQueueId")
    outbound_mode: TelephonyOutboundMode = Field(alias="outboundMode")
    """Exactly one member is set."""

    default_outbound_config: TelephonyOutboundConfig = Field(alias="defaultOutboundConfig")


class TelephonyChannelSubtypeConfigDict(TypedDict):
    capacity: NotRequired[float]
    connect_queue_id: NotRequired[str]
    outbound_mode: TelephonyOutboundModeDict
    default_outbound_config: TelephonyOutboundConfigDict
