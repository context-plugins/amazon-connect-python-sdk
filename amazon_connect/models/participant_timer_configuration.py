from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.participant_role import ParticipantRoleOrStr
from .enums.timer_type import TimerTypeOrStr
from .participant_timer_value import ParticipantTimerValue, ParticipantTimerValueDict


class ParticipantTimerConfiguration(SdkBaseModel):
    participant_role: ParticipantRoleOrStr = Field(alias="ParticipantRole")
    """The role of the participant in the chat conversation."""

    timer_type: TimerTypeOrStr = Field(alias="TimerType")
    """The type of timer. IDLE indicates the timer applies for considering a human chat participant as idle.
    DISCONNECT_NONCUSTOMER indicates the timer applies to automatically disconnecting a chat participant due to
    idleness."""

    timer_value: ParticipantTimerValue = Field(alias="TimerValue")
    """Exactly one member is set."""


class ParticipantTimerConfigurationDict(TypedDict):
    participant_role: ParticipantRoleOrStr
    timer_type: TimerTypeOrStr
    timer_value: ParticipantTimerValueDict
