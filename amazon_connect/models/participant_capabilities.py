from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.screen_share import ScreenShareOrStr
from .enums.video import VideoOrStr


class ParticipantCapabilities(SdkBaseModel):
    video: Optional[VideoOrStr] = Field(default=UNSET, alias="Video")
    """The configuration having the video and screen sharing capabilities for participants over the call."""

    screen_share: Optional[ScreenShareOrStr] = Field(default=UNSET, alias="ScreenShare")
    """The screen sharing capability that is enabled for the participant. SEND indicates the participant can share their
    screen."""


class ParticipantCapabilitiesDict(TypedDict):
    video: NotRequired[VideoOrStr]
    screen_share: NotRequired[ScreenShareOrStr]
