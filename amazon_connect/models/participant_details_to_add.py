from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.participant_role_participant_details_to_add import ParticipantRoleParticipantDetailsToAddOrStr
from .participant_capabilities import ParticipantCapabilities, ParticipantCapabilitiesDict


class ParticipantDetailsToAdd(SdkBaseModel):
    participant_role: Optional[ParticipantRoleParticipantDetailsToAddOrStr] = Field(
        default=UNSET, alias="ParticipantRole"
    )
    """The role of the participant being added."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the participant."""

    participant_capabilities: Optional[ParticipantCapabilities] = Field(default=UNSET, alias="ParticipantCapabilities")


class ParticipantDetailsToAddDict(TypedDict):
    participant_role: NotRequired[ParticipantRoleParticipantDetailsToAddOrStr]
    display_name: NotRequired[str]
    participant_capabilities: NotRequired[ParticipantCapabilitiesDict]
