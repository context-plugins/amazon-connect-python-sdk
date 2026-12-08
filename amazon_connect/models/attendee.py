from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Attendee(SdkBaseModel):
    attendee_id: Optional[str] = Field(default=UNSET, alias="AttendeeId")
    """The Amazon Chime SDK attendee ID."""

    join_token: Optional[str] = Field(default=UNSET, alias="JoinToken")
    """The join token used by the Amazon Chime SDK attendee."""


class AttendeeDict(TypedDict):
    attendee_id: NotRequired[str]
    join_token: NotRequired[str]
