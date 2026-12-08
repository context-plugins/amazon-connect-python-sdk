from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.participant_timer_action import ParticipantTimerActionOrStr


class ParticipantTimerValue(SdkBaseModel):
    """Exactly one member is set."""

    participant_timer_action: Optional[ParticipantTimerActionOrStr] = Field(
        default=UNSET, alias="ParticipantTimerAction"
    )
    """The timer action. Currently only one value is allowed: Unset. It deletes a timer."""

    participant_timer_duration_in_minutes: Optional[int] = Field(
        default=UNSET, alias="ParticipantTimerDurationInMinutes"
    )
    """The duration of a timer, in minutes."""


class ParticipantTimerValueDict(TypedDict):
    participant_timer_action: NotRequired[ParticipantTimerActionOrStr]
    participant_timer_duration_in_minutes: NotRequired[int]
