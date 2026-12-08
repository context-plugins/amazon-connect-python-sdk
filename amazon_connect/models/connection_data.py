from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attendee import Attendee, AttendeeDict
from .meeting import Meeting, MeetingDict


class ConnectionData(SdkBaseModel):
    attendee: Optional[Attendee] = Field(default=UNSET, alias="Attendee")
    meeting: Optional[Meeting] = Field(default=UNSET, alias="Meeting")


class ConnectionDataDict(TypedDict):
    attendee: NotRequired[AttendeeDict]
    meeting: NotRequired[MeetingDict]
