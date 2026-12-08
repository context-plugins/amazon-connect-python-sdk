from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_attributes import ContentAttributes, ContentAttributesDict
from .enums.type_web_notification_content import TypeWebNotificationContentOrStr


class WebNotificationContent(SdkBaseModel):
    type_: TypeWebNotificationContentOrStr = Field(alias="Type")
    """The type of web notification to send."""

    view_arn: Optional[str] = Field(default=UNSET, alias="ViewArn")
    """The Amazon Resource Name (ARN) of the view to render for the notification."""

    attributes: Optional[ContentAttributes] = Field(default=UNSET, alias="Attributes")


class WebNotificationContentDict(TypedDict):
    type_: TypeWebNotificationContentOrStr
    view_arn: NotRequired[str]
    attributes: NotRequired[ContentAttributesDict]
