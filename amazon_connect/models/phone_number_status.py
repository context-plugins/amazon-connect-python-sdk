from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_connect_service_phone_number_api import StatusAmazonConnectServicePhoneNumberApiOrStr


class PhoneNumberStatus(SdkBaseModel):
    status: Optional[StatusAmazonConnectServicePhoneNumberApiOrStr] = Field(default=UNSET, alias="Status")
    """The status."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The status message."""


class PhoneNumberStatusDict(TypedDict):
    status: NotRequired[StatusAmazonConnectServicePhoneNumberApiOrStr]
    message: NotRequired[str]
