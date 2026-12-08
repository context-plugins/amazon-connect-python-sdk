from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sms_outbound_config import SmsOutboundConfig, SmsOutboundConfigDict
from .sms_outbound_mode import SmsOutboundMode, SmsOutboundModeDict


class SmsChannelSubtypeConfig(SdkBaseModel):
    capacity: Optional[float] = UNSET
    outbound_mode: SmsOutboundMode = Field(alias="outboundMode")
    """Exactly one member is set."""

    default_outbound_config: SmsOutboundConfig = Field(alias="defaultOutboundConfig")


class SmsChannelSubtypeConfigDict(TypedDict):
    capacity: NotRequired[float]
    outbound_mode: SmsOutboundModeDict
    default_outbound_config: SmsOutboundConfigDict
