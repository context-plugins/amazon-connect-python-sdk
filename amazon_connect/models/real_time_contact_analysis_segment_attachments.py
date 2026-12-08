from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.participant_role_system import ParticipantRoleSystemOrStr
from .real_time_contact_analysis_attachment import (
    RealTimeContactAnalysisAttachment,
    RealTimeContactAnalysisAttachmentDict,
)
from .real_time_contact_analysis_time_data import RealTimeContactAnalysisTimeData, RealTimeContactAnalysisTimeDataDict


class RealTimeContactAnalysisSegmentAttachments(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the segment."""

    participant_id: str = Field(alias="ParticipantId")
    """The identifier of the participant."""

    participant_role: ParticipantRoleSystemOrStr = Field(alias="ParticipantRole")
    """The role of the participant. For example, is it a customer, agent, or system."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the participant. Can be redacted."""

    attachments: list[RealTimeContactAnalysisAttachment] = Field(alias="Attachments")
    """List of objects describing an individual attachment."""

    time: RealTimeContactAnalysisTimeData = Field(alias="Time")
    """Exactly one member is set."""


class RealTimeContactAnalysisSegmentAttachmentsDict(TypedDict):
    id: str
    participant_id: str
    participant_role: ParticipantRoleSystemOrStr
    display_name: NotRequired[str]
    attachments: list[RealTimeContactAnalysisAttachmentDict]
    time: RealTimeContactAnalysisTimeDataDict
