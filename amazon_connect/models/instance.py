from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.identity_management_type import IdentityManagementTypeOrStr
from .enums.instance_status import InstanceStatusOrStr
from .instance_status_reason import InstanceStatusReason, InstanceStatusReasonDict


class Instance(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the instance."""

    identity_management_type: Optional[IdentityManagementTypeOrStr] = Field(
        default=UNSET, alias="IdentityManagementType"
    )
    """The identity management type."""

    instance_alias: Optional[str] = Field(default=UNSET, alias="InstanceAlias")
    """The alias of instance."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """When the instance was created."""

    service_role: Optional[str] = Field(default=UNSET, alias="ServiceRole")
    """The service role of the instance."""

    instance_status: Optional[InstanceStatusOrStr] = Field(default=UNSET, alias="InstanceStatus")
    """The state of the instance."""

    status_reason: Optional[InstanceStatusReason] = Field(default=UNSET, alias="StatusReason")
    inbound_calls_enabled: Optional[bool] = Field(default=UNSET, alias="InboundCallsEnabled")
    """Whether inbound calls are enabled."""

    outbound_calls_enabled: Optional[bool] = Field(default=UNSET, alias="OutboundCallsEnabled")
    """Whether outbound calls are enabled."""

    instance_access_url: Optional[str] = Field(default=UNSET, alias="InstanceAccessUrl")
    """This URL allows contact center users to access the Connect Customer admin website."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags of an instance."""


class InstanceDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    identity_management_type: NotRequired[IdentityManagementTypeOrStr]
    instance_alias: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    service_role: NotRequired[str]
    instance_status: NotRequired[InstanceStatusOrStr]
    status_reason: NotRequired[InstanceStatusReasonDict]
    inbound_calls_enabled: NotRequired[bool]
    outbound_calls_enabled: NotRequired[bool]
    instance_access_url: NotRequired[str]
    tags: NotRequired[dict[str, str]]
