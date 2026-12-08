from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_contact_create_contact_request import ChannelContactCreateContactRequestOrStr
from .enums.initiate_as import InitiateAsOrStr
from .enums.initiation_method_contact_create_contact_request import InitiationMethodContactCreateContactRequestOrStr
from .reference import Reference, ReferenceDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict
from .user_info import UserInfo, UserInfoDict


class ContactCreateContactRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes, and can
    be accessed in flows just like any other contact attributes. There can be up to 32,768 UTF-8 bytes across all
    key-value pairs per contact. Attribute keys can include only alphanumeric, dash, and underscore characters."""

    references: Optional[dict[str, Reference]] = Field(default=UNSET, alias="References")
    """A formatted URL that is shown to an agent in the Contact Control Panel (CCP). Tasks can have the following
    reference types at the time of creation: URL | NUMBER | STRING | DATE | EMAIL | ATTACHMENT."""

    channel: ChannelContactCreateContactRequestOrStr = Field(alias="Channel")
    """The channel for the contact. The CHAT channel is not supported. The following information is incorrect. We're
    working to correct it."""

    initiation_method: InitiationMethodContactCreateContactRequestOrStr = Field(alias="InitiationMethod")
    """Indicates how the contact was initiated. CreateContact only supports the following initiation methods. Valid
    values by channel are: For VOICE: TRANSFER and the subtype connect:ExternalAudio For EMAIL: OUTBOUND | AGENT_REPLY |
    FLOW For TASK: API The other channels listed below are incorrect. We're working to correct this information."""

    expiry_duration_in_minutes: Optional[int] = Field(default=UNSET, alias="ExpiryDurationInMinutes")
    """Number of minutes the contact will be active for before expiring"""

    user_info: Optional[UserInfo] = Field(default=UNSET, alias="UserInfo")
    initiate_as: Optional[InitiateAsOrStr] = Field(default=UNSET, alias="InitiateAs")
    """Initial state of the contact when it's created. Only TASK channel contacts can be initiated with COMPLETED
    state."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a the contact."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the contact."""

    segment_attributes: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="SegmentAttributes")
    """A set of system defined key-value pairs stored on individual contact segments (unique contact ID) using an
    attribute map. The attributes are standard Connect Customer attributes. They can be accessed in flows. Attribute
    keys can include only alphanumeric, -, and _. This field can be used to set Segment Contact Expiry as a duration in
    minutes. To set contact expiry, a ValueMap must be specified containing the integer number of minutes the contact
    will be active for before expiring, with SegmentAttributes like { "connect:ContactExpiry": {"ValueMap" : {
    "ExpiryDuration": { "ValueInteger": 135}}}}"""

    previous_contact_id: Optional[str] = Field(default=UNSET, alias="PreviousContactId")
    """The ID of the previous contact when creating a transfer contact. This value can be provided only for external
    audio contacts. For more information, see Integrate Connect Customer Contact Lens with external voice systems in the
    Connect Customer Administrator Guide."""


class ContactCreateContactRequestDict(TypedDict):
    instance_id: str
    client_token: NotRequired[str]
    related_contact_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    references: NotRequired[dict[str, ReferenceDict]]
    channel: ChannelContactCreateContactRequestOrStr
    initiation_method: InitiationMethodContactCreateContactRequestOrStr
    expiry_duration_in_minutes: NotRequired[int]
    user_info: NotRequired[UserInfoDict]
    initiate_as: NotRequired[InitiateAsOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    segment_attributes: NotRequired[dict[str, SegmentAttributeValueDict]]
    previous_contact_id: NotRequired[str]
