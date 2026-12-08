from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attendee import Attendee, AttendeeDict
from .web_rtc_meeting import WebRtcMeeting, WebRtcMeetingDict


class WebRtcConnection(SdkBaseModel):
    attendee: Optional[Attendee] = Field(default=UNSET, alias="Attendee")
    meeting: Optional[WebRtcMeeting] = Field(default=UNSET, alias="Meeting")


class WebRtcConnectionDict(TypedDict):
    attendee: NotRequired[AttendeeDict]
    meeting: NotRequired[WebRtcMeetingDict]
