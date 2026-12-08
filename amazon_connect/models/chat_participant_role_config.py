from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .participant_timer_configuration import ParticipantTimerConfiguration, ParticipantTimerConfigurationDict


class ChatParticipantRoleConfig(SdkBaseModel):
    participant_timer_config_list: list[ParticipantTimerConfiguration] = Field(alias="ParticipantTimerConfigList")
    """A list of participant timers. You can specify any unique combination of role and timer type. Duplicate entries
    error out the request with a 400."""


class ChatParticipantRoleConfigDict(TypedDict):
    participant_timer_config_list: list[ParticipantTimerConfigurationDict]
