from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .after_contact_work_config_per_channel import (
    AfterContactWorkConfigPerChannel,
    AfterContactWorkConfigPerChannelDict,
)
from .auto_accept_config import AutoAcceptConfig, AutoAcceptConfigDict
from .persistent_connection_config import PersistentConnectionConfig, PersistentConnectionConfigDict
from .phone_number_config_amazon_connect_service_users_api import (
    PhoneNumberConfigAmazonConnectServiceUsersApi,
    PhoneNumberConfigAmazonConnectServiceUsersApiDict,
)
from .user_identity_info import UserIdentityInfo, UserIdentityInfoDict
from .user_phone_config import UserPhoneConfig, UserPhoneConfigDict
from .voice_enhancement_config import VoiceEnhancementConfig, VoiceEnhancementConfigDict


class User(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the user account."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the user account."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name assigned to the user account."""

    identity_info: Optional[UserIdentityInfo] = Field(default=UNSET, alias="IdentityInfo")
    phone_config: Optional[UserPhoneConfig] = Field(default=UNSET, alias="PhoneConfig")
    directory_user_id: Optional[str] = Field(default=UNSET, alias="DirectoryUserId")
    """The identifier of the user account in the directory used for identity management."""

    security_profile_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityProfileIds")
    """The identifiers of the security profiles for the user."""

    routing_profile_id: Optional[str] = Field(default=UNSET, alias="RoutingProfileId")
    """The identifier of the routing profile for the user."""

    hierarchy_group_id: Optional[str] = Field(default=UNSET, alias="HierarchyGroupId")
    """The identifier of the hierarchy group for the user."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    auto_accept_configs: Optional[list[AutoAcceptConfig]] = Field(default=UNSET, alias="AutoAcceptConfigs")
    """The list of auto-accept configuration settings for each channel."""

    after_contact_work_configs: Optional[list[AfterContactWorkConfigPerChannel]] = Field(
        default=UNSET, alias="AfterContactWorkConfigs"
    )
    """The list of after contact work (ACW) timeout configuration settings for each channel."""

    phone_number_configs: Optional[list[PhoneNumberConfigAmazonConnectServiceUsersApi]] = Field(
        default=UNSET, alias="PhoneNumberConfigs"
    )
    """The list of phone number configuration settings for each channel."""

    persistent_connection_configs: Optional[list[PersistentConnectionConfig]] = Field(
        default=UNSET, alias="PersistentConnectionConfigs"
    )
    """The list of persistent connection configuration settings for each channel."""

    voice_enhancement_configs: Optional[list[VoiceEnhancementConfig]] = Field(
        default=UNSET, alias="VoiceEnhancementConfigs"
    )
    """The list of voice enhancement configuration settings for each channel."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class UserDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    username: NotRequired[str]
    identity_info: NotRequired[UserIdentityInfoDict]
    phone_config: NotRequired[UserPhoneConfigDict]
    directory_user_id: NotRequired[str]
    security_profile_ids: NotRequired[list[str]]
    routing_profile_id: NotRequired[str]
    hierarchy_group_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    auto_accept_configs: NotRequired[list[AutoAcceptConfigDict]]
    after_contact_work_configs: NotRequired[list[AfterContactWorkConfigPerChannelDict]]
    phone_number_configs: NotRequired[list[PhoneNumberConfigAmazonConnectServiceUsersApiDict]]
    persistent_connection_configs: NotRequired[list[PersistentConnectionConfigDict]]
    voice_enhancement_configs: NotRequired[list[VoiceEnhancementConfigDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
