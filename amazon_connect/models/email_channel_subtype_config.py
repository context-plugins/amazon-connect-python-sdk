from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_outbound_config import EmailOutboundConfig, EmailOutboundConfigDict
from .email_outbound_mode import EmailOutboundMode, EmailOutboundModeDict


class EmailChannelSubtypeConfig(SdkBaseModel):
    capacity: Optional[float] = UNSET
    outbound_mode: EmailOutboundMode = Field(alias="outboundMode")
    """Exactly one member is set."""

    default_outbound_config: EmailOutboundConfig = Field(alias="defaultOutboundConfig")


class EmailChannelSubtypeConfigDict(TypedDict):
    capacity: NotRequired[float]
    outbound_mode: EmailOutboundModeDict
    default_outbound_config: EmailOutboundConfigDict
