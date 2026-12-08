from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_recipient import EmailRecipient, EmailRecipientDict


class AdditionalEmailRecipients(SdkBaseModel):
    to_list: Optional[list[EmailRecipient]] = Field(default=UNSET, alias="ToList")
    """List of additional TO email recipients for an email contact."""

    cc_list: Optional[list[EmailRecipient]] = Field(default=UNSET, alias="CcList")
    """List of additional CC email recipients for an email contact."""


class AdditionalEmailRecipientsDict(TypedDict):
    to_list: NotRequired[list[EmailRecipientDict]]
    cc_list: NotRequired[list[EmailRecipientDict]]
