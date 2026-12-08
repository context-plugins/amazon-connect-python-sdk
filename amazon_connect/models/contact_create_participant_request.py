from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_details_to_add import ParticipantDetailsToAdd, ParticipantDetailsToAddDict


class ContactCreateParticipantRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer. Supports contacts in the CHAT channel and
    VOICE (WebRTC) channels. For WebRTC calls, this should be the initial contact ID that was generated when the contact
    was first created (from the StartWebRTCContact API) in the VOICE channel"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    participant_details: ParticipantDetailsToAdd = Field(alias="ParticipantDetails")


class ContactCreateParticipantRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    client_token: NotRequired[str]
    participant_details: ParticipantDetailsToAddDict
