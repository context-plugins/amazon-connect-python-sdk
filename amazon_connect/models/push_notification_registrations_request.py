from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_configuration import ContactConfiguration, ContactConfigurationDict
from .enums.device_type import DeviceTypeOrStr


class PushNotificationRegistrationsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    pinpoint_app_arn: str = Field(alias="PinpointAppArn")
    """The Amazon Resource Name (ARN) of the Pinpoint application."""

    device_token: str = Field(alias="DeviceToken")
    """The push notification token issued by the Apple or Google gateways."""

    device_type: DeviceTypeOrStr = Field(alias="DeviceType")
    """The device type to use when sending the message."""

    contact_configuration: ContactConfiguration = Field(alias="ContactConfiguration")


class PushNotificationRegistrationsRequestDict(TypedDict):
    client_token: NotRequired[str]
    pinpoint_app_arn: str
    device_token: str
    device_type: DeviceTypeOrStr
    contact_configuration: ContactConfigurationDict
