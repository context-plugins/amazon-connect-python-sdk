from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_info import EmailAddressInfo, EmailAddressInfoDict
from .email_attachment import EmailAttachment, EmailAttachmentDict
from .inbound_additional_recipients import InboundAdditionalRecipients, InboundAdditionalRecipientsDict
from .inbound_email_content import InboundEmailContent, InboundEmailContentDict
from .reference import Reference, ReferenceDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict


class ContactEmailRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    from_email_address: EmailAddressInfo = Field(alias="FromEmailAddress")
    destination_email_address: str = Field(alias="DestinationEmailAddress")
    """The email address associated with the Connect Customer instance."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the email contact."""

    references: Optional[dict[str, Reference]] = Field(default=UNSET, alias="References")
    """A formatted URL that is shown to an agent in the Contact Control Panel (CCP). Emails can have the following
    reference types at the time of creation: URL | NUMBER | STRING | DATE. EMAIL | EMAIL_MESSAGE |ATTACHMENT are not a
    supported reference type during email creation."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a email that is shown to an agent in the Contact Control Panel (CCP)."""

    email_message: InboundEmailContent = Field(alias="EmailMessage")
    additional_recipients: Optional[InboundAdditionalRecipients] = Field(default=UNSET, alias="AdditionalRecipients")
    attachments: Optional[list[EmailAttachment]] = Field(default=UNSET, alias="Attachments")
    """List of S3 presigned URLs of email attachments and their file name."""

    contact_flow_id: Optional[str] = Field(default=UNSET, alias="ContactFlowId")
    """The identifier of the flow for initiating the emails. To see the ContactFlowId in the Connect Customer admin
    website, on the navigation menu go to Routing, Flows. Choose the flow. On the flow page, under the name of the flow,
    choose Show additional flow information. The ContactFlowId is the last part of the ARN, shown here in bold:
    arn:aws:connect:us-west-2:xxxxxxxxxxxx:instance/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx/contact-flow/846ec553-a005-41c0-8341-xxxxxxxxxxxx"""

    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The contactId that is related to this contact. Linking emails together by using RelatedContactID copies over
    contact attributes from the related email contact to the new email contact. All updates to user-defined attributes
    in the new email contact are limited to the individual contact ID. There are no limits to the number of contacts
    that can be linked by using RelatedContactId."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes, and can
    be accessed in flows just like any other contact attributes. There can be up to 32,768 UTF-8 bytes across all
    key-value pairs per contact. Attribute keys can include only alphanumeric, dash, and underscore characters."""

    segment_attributes: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="SegmentAttributes")
    """A set of system defined key-value pairs stored on individual contact segments using an attribute map. The
    attributes are standard Connect Customer attributes. They can be accessed in flows. Attribute keys can include only
    alphanumeric, -, and _. This field can be used to show channel subtype, such as connect:Guide. To set contact
    expiry, a ValueMap must be specified containing the integer number of minutes the contact will be active for before
    expiring, with SegmentAttributes like { "connect:ContactExpiry": {"ValueMap" : { "ExpiryDuration": {
    "ValueInteger":135}}}}."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ContactEmailRequestDict(TypedDict):
    instance_id: str
    from_email_address: EmailAddressInfoDict
    destination_email_address: str
    description: NotRequired[str]
    references: NotRequired[dict[str, ReferenceDict]]
    name: NotRequired[str]
    email_message: InboundEmailContentDict
    additional_recipients: NotRequired[InboundAdditionalRecipientsDict]
    attachments: NotRequired[list[EmailAttachmentDict]]
    contact_flow_id: NotRequired[str]
    related_contact_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    segment_attributes: NotRequired[dict[str, SegmentAttributeValueDict]]
    client_token: NotRequired[str]
