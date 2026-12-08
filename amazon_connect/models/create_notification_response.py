from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateNotificationResponse(SdkBaseModel):
    notification_id: str = Field(alias="NotificationId")
    """The unique identifier assigned to the created notification."""

    notification_arn: str = Field(alias="NotificationArn")
    """The Amazon Resource Name (ARN) of the created notification."""


class CreateNotificationResponseDict(TypedDict):
    notification_id: str
    notification_arn: str
