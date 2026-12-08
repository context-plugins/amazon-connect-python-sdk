from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.channel_amazon_connect_service_contacts_api import ChannelAmazonConnectServiceContactsApiOrStr
from .enums.initiation_method import InitiationMethodOrStr


class AssociatedContactSummary(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    contact_arn: Optional[str] = Field(default=UNSET, alias="ContactArn")
    """The Amazon Resource Name (ARN) of the contact"""

    initiation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InitiationTimestamp")
    """The date and time this contact was initiated, in UTC time."""

    disconnect_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DisconnectTimestamp")
    """The date and time that the customer endpoint disconnected from the current contact, in UTC time. In transfer
    scenarios, the DisconnectTimestamp of the previous contact indicates the date and time when that contact ended."""

    initial_contact_id: Optional[str] = Field(default=UNSET, alias="InitialContactId")
    """If this contact is related to other contacts, this is the ID of the initial contact."""

    previous_contact_id: Optional[str] = Field(default=UNSET, alias="PreviousContactId")
    """If this contact is not the first contact, this is the ID of the previous contact."""

    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The contactId that is related to this contact."""

    initiation_method: Optional[InitiationMethodOrStr] = Field(default=UNSET, alias="InitiationMethod")
    """Indicates how the contact was initiated."""

    channel: Optional[ChannelAmazonConnectServiceContactsApiOrStr] = Field(default=UNSET, alias="Channel")
    """How the contact reached your contact center."""


class AssociatedContactSummaryDict(TypedDict):
    contact_id: NotRequired[str]
    contact_arn: NotRequired[str]
    initiation_timestamp: NotRequired[RFC3339DateTime]
    disconnect_timestamp: NotRequired[RFC3339DateTime]
    initial_contact_id: NotRequired[str]
    previous_contact_id: NotRequired[str]
    related_contact_id: NotRequired[str]
    initiation_method: NotRequired[InitiationMethodOrStr]
    channel: NotRequired[ChannelAmazonConnectServiceContactsApiOrStr]
