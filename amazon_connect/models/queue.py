from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_enabled import StatusEnabledOrStr
from .outbound_caller_config import OutboundCallerConfig, OutboundCallerConfigDict
from .outbound_email_config import OutboundEmailConfig, OutboundEmailConfigDict


class Queue(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the queue."""

    queue_arn: Optional[str] = Field(default=UNSET, alias="QueueArn")
    """The Amazon Resource Name (ARN) for the queue."""

    queue_id: Optional[str] = Field(default=UNSET, alias="QueueId")
    """The identifier for the queue."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the queue."""

    outbound_caller_config: Optional[OutboundCallerConfig] = Field(default=UNSET, alias="OutboundCallerConfig")
    outbound_email_config: Optional[OutboundEmailConfig] = Field(default=UNSET, alias="OutboundEmailConfig")
    hours_of_operation_id: Optional[str] = Field(default=UNSET, alias="HoursOfOperationId")
    """The identifier for the hours of operation."""

    max_contacts: Optional[int] = Field(default=UNSET, alias="MaxContacts")
    """The maximum number of contacts that can be in the queue before it is considered full."""

    status: Optional[StatusEnabledOrStr] = Field(default=UNSET, alias="Status")
    """The status of the queue."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class QueueDict(TypedDict):
    name: NotRequired[str]
    queue_arn: NotRequired[str]
    queue_id: NotRequired[str]
    description: NotRequired[str]
    outbound_caller_config: NotRequired[OutboundCallerConfigDict]
    outbound_email_config: NotRequired[OutboundEmailConfigDict]
    hours_of_operation_id: NotRequired[str]
    max_contacts: NotRequired[int]
    status: NotRequired[StatusEnabledOrStr]
    tags: NotRequired[dict[str, str]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
