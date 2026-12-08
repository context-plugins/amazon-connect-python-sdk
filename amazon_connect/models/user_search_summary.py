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
from .user_identity_info_lite import UserIdentityInfoLite, UserIdentityInfoLiteDict
from .user_phone_config import UserPhoneConfig, UserPhoneConfigDict
from .voice_enhancement_config import VoiceEnhancementConfig, VoiceEnhancementConfigDict


class UserSearchSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the user."""

    directory_user_id: Optional[str] = Field(default=UNSET, alias="DirectoryUserId")
    """The directory identifier of the user."""

    hierarchy_group_id: Optional[str] = Field(default=UNSET, alias="HierarchyGroupId")
    """The identifier of the user's hierarchy group."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the user's summary."""

    identity_info: Optional[UserIdentityInfoLite] = Field(default=UNSET, alias="IdentityInfo")
    phone_config: Optional[UserPhoneConfig] = Field(default=UNSET, alias="PhoneConfig")
    routing_profile_id: Optional[str] = Field(default=UNSET, alias="RoutingProfileId")
    """The identifier of the user's routing profile."""

    security_profile_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityProfileIds")
    """The identifiers of the user's security profiles."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The name of the user."""

    auto_accept_configs: Optional[list[AutoAcceptConfig]] = Field(default=UNSET, alias="AutoAcceptConfigs")
    """The list of auto-accept configuration settings for each channel."""

    after_contact_work_configs: Optional[list[AfterContactWorkConfigPerChannel]] = Field(
        default=UNSET, alias="AfterContactWorkConfigs"
    )
    """The list of after contact work (ACW) timeout configuration settings for each channel."""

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


class UserSearchSummaryDict(TypedDict):
    arn: NotRequired[str]
    directory_user_id: NotRequired[str]
    hierarchy_group_id: NotRequired[str]
    id: NotRequired[str]
    identity_info: NotRequired[UserIdentityInfoLiteDict]
    phone_config: NotRequired[UserPhoneConfigDict]
    routing_profile_id: NotRequired[str]
    security_profile_ids: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
    username: NotRequired[str]
    auto_accept_configs: NotRequired[list[AutoAcceptConfigDict]]
    after_contact_work_configs: NotRequired[list[AfterContactWorkConfigPerChannelDict]]
    phone_number_configs: NotRequired[list[PhoneNumberConfigDict]]
    persistent_connection_configs: NotRequired[list[PersistentConnectionConfigDict]]
    voice_enhancement_configs: NotRequired[list[VoiceEnhancementConfigDict]]
