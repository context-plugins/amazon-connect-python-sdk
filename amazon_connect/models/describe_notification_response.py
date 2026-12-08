from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .notification import Notification, NotificationDict


class DescribeNotificationResponse(SdkBaseModel):
    notification: Notification = Field(alias="Notification")


class DescribeNotificationResponseDict(TypedDict):
    notification: NotificationDict
