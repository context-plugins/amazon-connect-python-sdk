from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebNotificationContext(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    browser_id: Optional[str] = Field(default=UNSET, alias="browserId")


class WebNotificationContextDict(TypedDict):
    session_id: NotRequired[str]
    browser_id: NotRequired[str]
