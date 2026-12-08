from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_config import EmailAddressConfig, EmailAddressConfigDict
from .outbound_caller_config import OutboundCallerConfig, OutboundCallerConfigDict
from .outbound_email_config import OutboundEmailConfig, OutboundEmailConfigDict


class QueuesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the queue."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the queue."""

    outbound_caller_config: Optional[OutboundCallerConfig] = Field(default=UNSET, alias="OutboundCallerConfig")
    outbound_email_config: Optional[OutboundEmailConfig] = Field(default=UNSET, alias="OutboundEmailConfig")
    hours_of_operation_id: str = Field(alias="HoursOfOperationId")
    """The identifier for the hours of operation."""

    max_contacts: Optional[int] = Field(default=UNSET, alias="MaxContacts")
    """The maximum number of contacts that can be in the queue before it is considered full."""

    quick_connect_ids: Optional[list[str]] = Field(default=UNSET, alias="QuickConnectIds")
    """The quick connects available to agents who are working the queue."""

    email_addresses_config: Optional[list[EmailAddressConfig]] = Field(default=UNSET, alias="EmailAddressesConfig")
    """Configuration list containing the email addresses to associate with the queue during creation. Each configuration
    specifies an email address ID that agents can select when handling email contacts in this queue."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class QueuesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    outbound_caller_config: NotRequired[OutboundCallerConfigDict]
    outbound_email_config: NotRequired[OutboundEmailConfigDict]
    hours_of_operation_id: str
    max_contacts: NotRequired[int]
    quick_connect_ids: NotRequired[list[str]]
    email_addresses_config: NotRequired[list[EmailAddressConfigDict]]
    tags: NotRequired[dict[str, str]]
