from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_info import EmailAddressInfo, EmailAddressInfoDict


class NullableAdditionalRecipients(SdkBaseModel):
    cc_email_addresses: Optional[list[EmailAddressInfo]] = Field(default=UNSET, alias="CcEmailAddresses")
    """The additional CC email address recipients. You can specify up to 50 addresses. Provide an empty list to clear
    the existing CC recipients."""


class NullableAdditionalRecipientsDict(TypedDict):
    cc_email_addresses: NotRequired[list[EmailAddressInfoDict]]
