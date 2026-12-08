from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contact_participant_role import ContactParticipantRoleOrStr


class EvaluationContactParticipant(SdkBaseModel):
    contact_participant_role: Optional[ContactParticipantRoleOrStr] = Field(
        default=UNSET, alias="ContactParticipantRole"
    )
    """The role of the contact participant."""

    contact_participant_id: Optional[str] = Field(default=UNSET, alias="ContactParticipantId")
    """The identifier for the contact participant."""


class EvaluationContactParticipantDict(TypedDict):
    contact_participant_role: NotRequired[ContactParticipantRoleOrStr]
    contact_participant_id: NotRequired[str]
