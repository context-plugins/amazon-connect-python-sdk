from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.identity_management_type_instance_summary import IdentityManagementTypeInstanceSummaryOrStr
from .enums.instance_status import InstanceStatusOrStr


class InstanceSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the instance."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the instance."""

    identity_management_type: Optional[IdentityManagementTypeInstanceSummaryOrStr] = Field(
        default=UNSET, alias="IdentityManagementType"
    )
    """The identity management type of the instance."""

    instance_alias: Optional[str] = Field(default=UNSET, alias="InstanceAlias")
    """The alias of the instance."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """When the instance was created."""

    service_role: Optional[str] = Field(default=UNSET, alias="ServiceRole")
    """The service role of the instance."""

    instance_status: Optional[InstanceStatusOrStr] = Field(default=UNSET, alias="InstanceStatus")
    """The state of the instance."""

    inbound_calls_enabled: Optional[bool] = Field(default=UNSET, alias="InboundCallsEnabled")
    """Whether inbound calls are enabled."""

    outbound_calls_enabled: Optional[bool] = Field(default=UNSET, alias="OutboundCallsEnabled")
    """Whether outbound calls are enabled."""

    instance_access_url: Optional[str] = Field(default=UNSET, alias="InstanceAccessUrl")
    """This URL allows contact center users to access the Connect Customer admin website."""


class InstanceSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    identity_management_type: NotRequired[IdentityManagementTypeInstanceSummaryOrStr]
    instance_alias: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    service_role: NotRequired[str]
    instance_status: NotRequired[InstanceStatusOrStr]
    inbound_calls_enabled: NotRequired[bool]
    outbound_calls_enabled: NotRequired[bool]
    instance_access_url: NotRequired[str]
