from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_participant_role_config_channel_info import (
    UpdateParticipantRoleConfigChannelInfo,
    UpdateParticipantRoleConfigChannelInfoDict,
)


class ContactParticipantRoleConfigRequest(SdkBaseModel):
    channel_configuration: UpdateParticipantRoleConfigChannelInfo = Field(alias="ChannelConfiguration")
    """Exactly one member is set."""


class ContactParticipantRoleConfigRequestDict(TypedDict):
    channel_configuration: UpdateParticipantRoleConfigChannelInfoDict
