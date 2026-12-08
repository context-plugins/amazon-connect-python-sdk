from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .after_contact_work_config_per_channel import (
    AfterContactWorkConfigPerChannel,
    AfterContactWorkConfigPerChannelDict,
)
from .auto_accept_config import AutoAcceptConfig, AutoAcceptConfigDict
from .persistent_connection_config import PersistentConnectionConfig, PersistentConnectionConfigDict
from .phone_number_config import PhoneNumberConfig, PhoneNumberConfigDict
from .voice_enhancement_config import VoiceEnhancementConfig, VoiceEnhancementConfigDict


class UsersConfigRequest(SdkBaseModel):
    auto_accept_configs: Optional[list[AutoAcceptConfig]] = Field(default=UNSET, alias="AutoAcceptConfigs")
    """The list of auto-accept configuration settings for each channel. When auto-accept is enabled for a channel,
    available agents are automatically connected to contacts from that channel without needing to manually accept.
    Auto-accept connects agents to contacts in less than one second."""

    after_contact_work_configs: Optional[list[AfterContactWorkConfigPerChannel]] = Field(
        default=UNSET, alias="AfterContactWorkConfigs"
    )
    """The list of after contact work (ACW) timeout configuration settings for each channel. ACW timeout specifies how
    many seconds agents have for after contact work, such as entering notes about the contact. The minimum setting is 1
    second, and the maximum is 2,000,000 seconds (24 days). Enter 0 for an indefinite amount of time, meaning agents
    must manually choose to end ACW."""

    phone_number_configs: Optional[list[PhoneNumberConfig]] = Field(default=UNSET, alias="PhoneNumberConfigs")
    """The list of phone number configuration settings for each channel."""

    persistent_connection_configs: Optional[list[PersistentConnectionConfig]] = Field(
        default=UNSET, alias="PersistentConnectionConfigs"
    )
    """The list of persistent connection configuration settings for each channel."""

    voice_enhancement_configs: Optional[list[VoiceEnhancementConfig]] = Field(
        default=UNSET, alias="VoiceEnhancementConfigs"
    )
    """The list of voice enhancement configuration settings for each channel."""


class UsersConfigRequestDict(TypedDict):
    auto_accept_configs: NotRequired[list[AutoAcceptConfigDict]]
    after_contact_work_configs: NotRequired[list[AfterContactWorkConfigPerChannelDict]]
    phone_number_configs: NotRequired[list[PhoneNumberConfigDict]]
    persistent_connection_configs: NotRequired[list[PersistentConnectionConfigDict]]
    voice_enhancement_configs: NotRequired[list[VoiceEnhancementConfigDict]]
