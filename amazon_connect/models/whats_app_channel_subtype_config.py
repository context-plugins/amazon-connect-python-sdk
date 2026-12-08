from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .whats_app_outbound_config import WhatsAppOutboundConfig, WhatsAppOutboundConfigDict
from .whats_app_outbound_mode import WhatsAppOutboundMode, WhatsAppOutboundModeDict


class WhatsAppChannelSubtypeConfig(SdkBaseModel):
    capacity: Optional[float] = UNSET
    outbound_mode: WhatsAppOutboundMode = Field(alias="outboundMode")
    """Exactly one member is set."""

    default_outbound_config: WhatsAppOutboundConfig = Field(alias="defaultOutboundConfig")


class WhatsAppChannelSubtypeConfigDict(TypedDict):
    capacity: NotRequired[float]
    outbound_mode: WhatsAppOutboundModeDict
    default_outbound_config: WhatsAppOutboundConfigDict
