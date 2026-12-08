from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_channel_subtype_parameters import EmailChannelSubtypeParameters, EmailChannelSubtypeParametersDict
from .sms_channel_subtype_parameters import SmsChannelSubtypeParameters, SmsChannelSubtypeParametersDict
from .telephony_channel_subtype_parameters import (
    TelephonyChannelSubtypeParameters,
    TelephonyChannelSubtypeParametersDict,
)
from .whats_app_channel_subtype_parameters import WhatsAppChannelSubtypeParameters, WhatsAppChannelSubtypeParametersDict


class ChannelSubtypeParameters(SdkBaseModel):
    """Exactly one member is set."""

    telephony: Optional[TelephonyChannelSubtypeParameters] = UNSET
    sms: Optional[SmsChannelSubtypeParameters] = UNSET
    email: Optional[EmailChannelSubtypeParameters] = UNSET
    whats_app: Optional[WhatsAppChannelSubtypeParameters] = Field(default=UNSET, alias="whatsApp")


class ChannelSubtypeParametersDict(TypedDict):
    telephony: NotRequired[TelephonyChannelSubtypeParametersDict]
    sms: NotRequired[SmsChannelSubtypeParametersDict]
    email: NotRequired[EmailChannelSubtypeParametersDict]
    whats_app: NotRequired[WhatsAppChannelSubtypeParametersDict]
