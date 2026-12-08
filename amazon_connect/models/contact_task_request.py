from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reference import Reference, ReferenceDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict
from .task_attachment import TaskAttachment, TaskAttachmentDict


class ContactTaskRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    previous_contact_id: Optional[str] = Field(default=UNSET, alias="PreviousContactId")
    """The identifier of the previous chat, voice, or task contact. Any updates to user-defined attributes to task
    contacts linked using the same PreviousContactID will affect every contact in the chain. There can be a maximum of
    12 linked task contacts in a chain."""

    contact_flow_id: Optional[str] = Field(default=UNSET, alias="ContactFlowId")
    """The identifier of the flow for initiating the tasks. To see the ContactFlowId in the Connect Customer admin
    website, on the navigation menu go to Routing, Flows. Choose the flow. On the flow page, under the name of the flow,
    choose Show additional flow information. The ContactFlowId is the last part of the ARN, shown here in bold:
    arn:aws:connect:us-west-2:xxxxxxxxxxxx:instance/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx/contact-flow/846ec553-a005-41c0-8341-xxxxxxxxxxxx"""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes, and can
    be accessed in flows just like any other contact attributes. There can be up to 32,768 UTF-8 bytes across all
    key-value pairs per contact. Attribute keys can include only alphanumeric, dash, and underscore characters."""

    name: str = Field(alias="Name")
    """The name of a task that is shown to an agent in the Contact Control Panel (CCP)."""

    references: Optional[dict[str, Reference]] = Field(default=UNSET, alias="References")
    """A formatted URL that is shown to an agent in the Contact Control Panel (CCP). Tasks can have the following
    reference types at the time of creation: URL | NUMBER | STRING | DATE | EMAIL. ATTACHMENT is not a supported
    reference type during task creation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the task that is shown to an agent in the Contact Control Panel (CCP)."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    scheduled_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScheduledTime")
    """The timestamp, in Unix Epoch seconds format, at which to start running the inbound flow. The scheduled time
    cannot be in the past. It must be within up to 6 days in future."""

    task_template_id: Optional[str] = Field(default=UNSET, alias="TaskTemplateId")
    """A unique identifier for the task template. For more information about task templates, see Create task templates
    in the Connect Customer Administrator Guide."""

    quick_connect_id: Optional[str] = Field(default=UNSET, alias="QuickConnectId")
    """The identifier for the quick connect. Tasks that are created by using QuickConnectId will use the flow that is
    defined on agent or queue quick connect. For more information about quick connects, see Create quick connects."""

    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The contactId that is related to this contact. Linking tasks together by using RelatedContactID copies over
    contact attributes from the related task contact to the new task contact. All updates to user-defined attributes in
    the new task contact are limited to the individual contact ID, unlike what happens when tasks are linked by using
    PreviousContactID. There are no limits to the number of contacts that can be linked by using RelatedContactId."""

    segment_attributes: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="SegmentAttributes")
    """A set of system defined key-value pairs stored on individual contact segments (unique contact ID) using an
    attribute map. The attributes are standard Connect Customer attributes. They can be accessed in flows. Attribute
    keys can include only alphanumeric, -, and _. This field can be used to set Contact Expiry as a duration in minutes
    and set a UserId for the User who created a task. To set contact expiry, a ValueMap must be specified containing the
    integer number of minutes the contact will be active for before expiring, with SegmentAttributes like {
    "connect:ContactExpiry": {"ValueMap" : { "E"""

    attachments: Optional[list[TaskAttachment]] = Field(default=UNSET, alias="Attachments")
    """List of S3 presigned URLs of task attachments and their file name. You can have a maximum of 5 attachments per
    task."""


class ContactTaskRequestDict(TypedDict):
    instance_id: str
    previous_contact_id: NotRequired[str]
    contact_flow_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    name: str
    references: NotRequired[dict[str, ReferenceDict]]
    description: NotRequired[str]
    client_token: NotRequired[str]
    scheduled_time: NotRequired[RFC3339DateTime]
    task_template_id: NotRequired[str]
    quick_connect_id: NotRequired[str]
    related_contact_id: NotRequired[str]
    segment_attributes: NotRequired[dict[str, SegmentAttributeValueDict]]
    attachments: NotRequired[list[TaskAttachmentDict]]
