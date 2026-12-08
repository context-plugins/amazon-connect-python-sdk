from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_info import EmailAddressInfo, EmailAddressInfoDict
from .outbound_additional_recipients import OutboundAdditionalRecipients, OutboundAdditionalRecipientsDict
from .outbound_email_content import OutboundEmailContent, OutboundEmailContentDict


class ContactOutboundEmailRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    from_email_address: Optional[EmailAddressInfo] = Field(default=UNSET, alias="FromEmailAddress")
    destination_email_address: EmailAddressInfo = Field(alias="DestinationEmailAddress")
    additional_recipients: Optional[OutboundAdditionalRecipients] = Field(default=UNSET, alias="AdditionalRecipients")
    email_message: OutboundEmailContent = Field(alias="EmailMessage")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ContactOutboundEmailRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    from_email_address: NotRequired[EmailAddressInfoDict]
    destination_email_address: EmailAddressInfoDict
    additional_recipients: NotRequired[OutboundAdditionalRecipientsDict]
    email_message: OutboundEmailContentDict
    client_token: NotRequired[str]
