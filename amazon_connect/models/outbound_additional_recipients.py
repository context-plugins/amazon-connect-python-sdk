from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_info import EmailAddressInfo, EmailAddressInfoDict


class OutboundAdditionalRecipients(SdkBaseModel):
    cc_email_addresses: Optional[list[EmailAddressInfo]] = Field(default=UNSET, alias="CcEmailAddresses")
    """Information about the additional CC email address recipients. Email recipients are limited to 50 total addresses:
    1 required recipient in the DestinationEmailAddress field and up to 49 recipients in the 'CcEmailAddresses'
    field."""


class OutboundAdditionalRecipientsDict(TypedDict):
    cc_email_addresses: NotRequired[list[EmailAddressInfoDict]]
