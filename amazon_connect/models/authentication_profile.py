from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AuthenticationProfile(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique identifier for the authentication profile."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) for the authentication profile."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the authentication profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the authentication profile."""

    allowed_ips: Optional[list[str]] = Field(default=UNSET, alias="AllowedIps")
    """A list of IP address range strings that are allowed to access the Connect Customer instance. For more information
    about how to configure IP addresses, see Configure IP address based access control in the Connect Customer
    Administrator Guide."""

    blocked_ips: Optional[list[str]] = Field(default=UNSET, alias="BlockedIps")
    """A list of IP address range strings that are blocked from accessing the Connect Customer instance. For more
    information about how to configure IP addresses, see Configure IP address based access control in the Connect
    Customer Administrator Guide."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Shows whether the authentication profile is the default authentication profile for the Connect Customer instance.
    The default authentication profile applies to all agents in an Connect Customer instance, unless overridden by
    another authentication profile."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp when the authentication profile was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when the authentication profile was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where the authentication profile was last modified."""

    periodic_session_duration: Optional[int] = Field(default=UNSET, alias="PeriodicSessionDuration")
    """The short lived session duration configuration for users logged in to Connect Customer, in minutes. This value
    determines the maximum possible time before an agent is authenticated. For more information, see Configure the
    session duration in the Connect Customer Administrator Guide."""

    max_session_duration: Optional[int] = Field(default=UNSET, alias="MaxSessionDuration")
    """The long lived session duration for users logged in to Connect Customer, in minutes. After this time period,
    users must log in again. For more information, see Configure the session duration in the Connect Customer
    Administrator Guide."""

    session_inactivity_duration: Optional[int] = Field(default=UNSET, alias="SessionInactivityDuration")
    """The period, in minutes, before an agent is automatically signed out of the contact center when they go
    inactive."""

    session_inactivity_handling_enabled: Optional[bool] = Field(default=UNSET, alias="SessionInactivityHandlingEnabled")
    """Determines if automatic logout on user inactivity is enabled."""


class AuthenticationProfileDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    allowed_ips: NotRequired[list[str]]
    blocked_ips: NotRequired[list[str]]
    is_default: NotRequired[bool]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    periodic_session_duration: NotRequired[int]
    max_session_duration: NotRequired[int]
    session_inactivity_duration: NotRequired[int]
    session_inactivity_handling_enabled: NotRequired[bool]
