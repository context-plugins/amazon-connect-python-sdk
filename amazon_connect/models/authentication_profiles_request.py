from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthenticationProfilesRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the authentication profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the authentication profile."""

    allowed_ips: Optional[list[str]] = Field(default=UNSET, alias="AllowedIps")
    """A list of IP address range strings that are allowed to access the instance. For more information on how to
    configure IP addresses, seeConfigure session timeouts in the Connect Customer Administrator Guide."""

    blocked_ips: Optional[list[str]] = Field(default=UNSET, alias="BlockedIps")
    """A list of IP address range strings that are blocked from accessing the instance. For more information on how to
    configure IP addresses, For more information on how to configure IP addresses, see Configure IP-based access control
    in the Connect Customer Administrator Guide."""

    periodic_session_duration: Optional[int] = Field(default=UNSET, alias="PeriodicSessionDuration")
    """The short lived session duration configuration for users logged in to Connect Customer, in minutes. This value
    determines the maximum possible time before an agent is authenticated. For more information, For more information on
    how to configure IP addresses, see Configure session timeouts in the Connect Customer Administrator Guide."""

    session_inactivity_duration: Optional[int] = Field(default=UNSET, alias="SessionInactivityDuration")
    """The period, in minutes, before an agent is automatically signed out of the contact center when they go
    inactive."""

    session_inactivity_handling_enabled: Optional[bool] = Field(default=UNSET, alias="SessionInactivityHandlingEnabled")
    """Determines if automatic logout on user inactivity is enabled."""


class AuthenticationProfilesRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    allowed_ips: NotRequired[list[str]]
    blocked_ips: NotRequired[list[str]]
    periodic_session_duration: NotRequired[int]
    session_inactivity_duration: NotRequired[int]
    session_inactivity_handling_enabled: NotRequired[bool]
