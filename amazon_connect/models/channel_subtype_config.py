from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_channel_subtype_config import EmailChannelSubtypeConfig, EmailChannelSubtypeConfigDict
from .sms_channel_subtype_config import SmsChannelSubtypeConfig, SmsChannelSubtypeConfigDict
from .telephony_channel_subtype_config import TelephonyChannelSubtypeConfig, TelephonyChannelSubtypeConfigDict
from .whats_app_channel_subtype_config import WhatsAppChannelSubtypeConfig, WhatsAppChannelSubtypeConfigDict


class ChannelSubtypeConfig(SdkBaseModel):
    telephony: Optional[TelephonyChannelSubtypeConfig] = UNSET
    sms: Optional[SmsChannelSubtypeConfig] = UNSET
    email: Optional[EmailChannelSubtypeConfig] = UNSET
    whats_app: Optional[WhatsAppChannelSubtypeConfig] = Field(default=UNSET, alias="whatsApp")


class ChannelSubtypeConfigDict(TypedDict):
    telephony: NotRequired[TelephonyChannelSubtypeConfigDict]
    sms: NotRequired[SmsChannelSubtypeConfigDict]
    email: NotRequired[EmailChannelSubtypeConfigDict]
    whats_app: NotRequired[WhatsAppChannelSubtypeConfigDict]
