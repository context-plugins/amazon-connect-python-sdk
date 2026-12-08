from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_info import EmailAddressInfo, EmailAddressInfoDict


class InboundAdditionalRecipients(SdkBaseModel):
    to_addresses: Optional[list[EmailAddressInfo]] = Field(default=UNSET, alias="ToAddresses")
    """The additional recipients information present in to list. You must have 1 required recipient
    (DestinationEmailAddress). You can then specify up to 49 additional recipients (across ToAddresses and CcAddresses),
    for a total of 50 recipients."""

    cc_addresses: Optional[list[EmailAddressInfo]] = Field(default=UNSET, alias="CcAddresses")
    """The additional recipients information present in cc list. You must have 1 required recipient
    (DestinationEmailAddress). You can then specify up to 49 additional recipients (across ToAddresses and CcAddresses),
    for a total of 50 recipients."""


class InboundAdditionalRecipientsDict(TypedDict):
    to_addresses: NotRequired[list[EmailAddressInfoDict]]
    cc_addresses: NotRequired[list[EmailAddressInfoDict]]
