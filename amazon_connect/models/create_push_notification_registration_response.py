from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreatePushNotificationRegistrationResponse(SdkBaseModel):
    registration_id: str = Field(alias="RegistrationId")
    """The identifier for the registration."""


class CreatePushNotificationRegistrationResponseDict(TypedDict):
    registration_id: str
