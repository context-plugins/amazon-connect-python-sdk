from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.participant_role_system import ParticipantRoleSystemOrStr
from .real_time_contact_analysis_time_data import RealTimeContactAnalysisTimeData, RealTimeContactAnalysisTimeDataDict


class RealTimeContactAnalysisSegmentEvent(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the contact event."""

    participant_id: Optional[str] = Field(default=UNSET, alias="ParticipantId")
    """The identifier of the participant."""

    participant_role: Optional[ParticipantRoleSystemOrStr] = Field(default=UNSET, alias="ParticipantRole")
    """The role of the participant. For example, is it a customer, agent, or system."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the participant. Can be redacted."""

    event_type: str = Field(alias="EventType")
    """Type of the event. For example, application/vnd.amazonaws.connect.event.participant.left."""

    time: RealTimeContactAnalysisTimeData = Field(alias="Time")
    """Exactly one member is set."""


class RealTimeContactAnalysisSegmentEventDict(TypedDict):
    id: str
    participant_id: NotRequired[str]
    participant_role: NotRequired[ParticipantRoleSystemOrStr]
    display_name: NotRequired[str]
    event_type: str
    time: RealTimeContactAnalysisTimeDataDict
