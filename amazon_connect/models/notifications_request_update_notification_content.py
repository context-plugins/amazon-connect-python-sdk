from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotificationsRequestUpdateNotificationContent(SdkBaseModel):
    content: dict[str, str] = Field(alias="Content")
    """The updated localized content of the notification. A map of locale codes and values. Maximum 500 visible
    characters per locale."""


class NotificationsRequestUpdateNotificationContentDict(TypedDict):
    content: dict[str, str]
