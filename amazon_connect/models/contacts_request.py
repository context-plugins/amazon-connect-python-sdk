from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict
from .nullable_additional_recipients import NullableAdditionalRecipients, NullableAdditionalRecipientsDict
from .queue_info_input import QueueInfoInput, QueueInfoInputDict
from .reference import Reference, ReferenceDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict
from .user_info import UserInfo, UserInfoDict


class ContactsRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the contact."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the contact."""

    references: Optional[dict[str, Reference]] = Field(default=UNSET, alias="References")
    """Well-formed data on contact, shown to agents on Contact Control Panel (CCP)."""

    segment_attributes: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="SegmentAttributes")
    """A set of system defined key-value pairs stored on individual contact segments (unique contact ID) using an
    attribute map. The attributes are standard Connect Customer attributes. They can be accessed in flows. Attribute
    keys can include only alphanumeric, -, and _. This field can be used to show channel subtype, such as connect:Guide.
    Contact Expiry, and user-defined attributes (String - String) that are defined in predefined attributes, can be
    updated by using the UpdateContact API."""

    queue_info: Optional[QueueInfoInput] = Field(default=UNSET, alias="QueueInfo")
    user_info: Optional[UserInfo] = Field(default=UNSET, alias="UserInfo")
    customer_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="CustomerEndpoint")
    system_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="SystemEndpoint")
    additional_recipients: Optional[NullableAdditionalRecipients] = Field(default=UNSET, alias="AdditionalRecipients")


class ContactsRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    references: NotRequired[dict[str, ReferenceDict]]
    segment_attributes: NotRequired[dict[str, SegmentAttributeValueDict]]
    queue_info: NotRequired[QueueInfoInputDict]
    user_info: NotRequired[UserInfoDict]
    customer_endpoint: NotRequired[EndpointDict]
    system_endpoint: NotRequired[EndpointDict]
    additional_recipients: NotRequired[NullableAdditionalRecipientsDict]
