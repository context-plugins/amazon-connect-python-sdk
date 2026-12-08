from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_management_type_instance_request import IdentityManagementTypeInstanceRequestOrStr


class InstanceRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token."""

    identity_management_type: IdentityManagementTypeInstanceRequestOrStr = Field(alias="IdentityManagementType")
    """The type of identity management for your Connect Customer users."""

    instance_alias: Optional[str] = Field(default=UNSET, alias="InstanceAlias")
    """The name for your instance."""

    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier for the directory."""

    inbound_calls_enabled: bool = Field(alias="InboundCallsEnabled")
    """Your contact center handles incoming contacts."""

    outbound_calls_enabled: bool = Field(alias="OutboundCallsEnabled")
    """Your contact center allows outbound calls."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1",
    "key2":"value2"} }."""


class InstanceRequestDict(TypedDict):
    client_token: NotRequired[str]
    identity_management_type: IdentityManagementTypeInstanceRequestOrStr
    instance_alias: NotRequired[str]
    directory_id: NotRequired[str]
    inbound_calls_enabled: bool
    outbound_calls_enabled: bool
    tags: NotRequired[dict[str, str]]
