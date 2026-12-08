from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_monitor_capability import AllowedMonitorCapabilityOrStr


class ContactMonitorRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact."""

    user_id: str = Field(alias="UserId")
    """The identifier of the user account."""

    allowed_monitor_capabilities: Optional[list[AllowedMonitorCapabilityOrStr]] = Field(
        default=UNSET, alias="AllowedMonitorCapabilities"
    )
    """Specify which monitoring actions the user is allowed to take. For example, whether the user is allowed to
    escalate from silent monitoring to barge. AllowedMonitorCapabilities is required if barge is enabled."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ContactMonitorRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    user_id: str
    allowed_monitor_capabilities: NotRequired[list[AllowedMonitorCapabilityOrStr]]
    client_token: NotRequired[str]
