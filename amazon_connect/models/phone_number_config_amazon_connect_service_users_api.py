from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_phone_number_config import ChannelPhoneNumberConfigOrStr
from .enums.phone_type_phone_number_config import PhoneTypePhoneNumberConfigOrStr


class PhoneNumberConfigAmazonConnectServiceUsersApi(SdkBaseModel):
    channel: ChannelPhoneNumberConfigOrStr = Field(alias="Channel")
    """The channel for this phone number configuration. Only VOICE is supported for this data type."""

    phone_type: PhoneTypePhoneNumberConfigOrStr = Field(alias="PhoneType")
    """The phone type. Valid values: SOFT_PHONE, DESK_PHONE."""

    phone_number: Optional[str] = Field(default=UNSET, alias="PhoneNumber")
    """The phone number for the user's desk phone."""


class PhoneNumberConfigAmazonConnectServiceUsersApiDict(TypedDict):
    channel: ChannelPhoneNumberConfigOrStr
    phone_type: PhoneTypePhoneNumberConfigOrStr
    phone_number: NotRequired[str]
