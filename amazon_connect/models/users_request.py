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
from .phone_number_config_amazon_connect_service_users_api import (
    PhoneNumberConfigAmazonConnectServiceUsersApi,
    PhoneNumberConfigAmazonConnectServiceUsersApiDict,
)
from .user_identity_info import UserIdentityInfo, UserIdentityInfoDict
from .user_phone_config import UserPhoneConfig, UserPhoneConfigDict
from .voice_enhancement_config import VoiceEnhancementConfig, VoiceEnhancementConfigDict


class UsersRequest(SdkBaseModel):
    username: str = Field(alias="Username")
    r"""The user name for the account. For instances not using SAML for identity management, the user name can include
    up to 20 characters. If you are using SAML for identity management, the user name can include up to 64 characters
    from [a-zA-Z0-9_-.\@]+. Username can include @ only if used in an email format. For example: Correct: testuser
    Correct: testuser@example.com Incorrect: testuser@example"""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password for the user account. A password is required if you are using Connect Customer for identity
    management. Otherwise, it is an error to include a password."""

    identity_info: Optional[UserIdentityInfo] = Field(default=UNSET, alias="IdentityInfo")
    phone_config: Optional[UserPhoneConfig] = Field(default=UNSET, alias="PhoneConfig")
    directory_user_id: Optional[str] = Field(default=UNSET, alias="DirectoryUserId")
    """The identifier of the user account in the directory used for identity management. If Connect Customer cannot
    access the directory, you can specify this identifier to authenticate users. If you include the identifier, we
    assume that Connect Customer cannot access the directory. Otherwise, the identity information is used to
    authenticate users from your directory. This parameter is required if you are using an existing directory for
    identity management in Connect Customer when Connect Customer cannot access your directory to authenticate users. If
    you are using SAML for identity management and i"""

    security_profile_ids: list[str] = Field(alias="SecurityProfileIds")
    """The identifier of the security profile for the user."""

    routing_profile_id: str = Field(alias="RoutingProfileId")
    """The identifier of the routing profile for the user."""

    hierarchy_group_id: Optional[str] = Field(default=UNSET, alias="HierarchyGroupId")
    """The identifier of the hierarchy group for the user."""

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

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class UsersRequestDict(TypedDict):
    username: str
    password: NotRequired[str]
    identity_info: NotRequired[UserIdentityInfoDict]
    phone_config: NotRequired[UserPhoneConfigDict]
    directory_user_id: NotRequired[str]
    security_profile_ids: list[str]
    routing_profile_id: str
    hierarchy_group_id: NotRequired[str]
    auto_accept_configs: NotRequired[list[AutoAcceptConfigDict]]
    after_contact_work_configs: NotRequired[list[AfterContactWorkConfigPerChannelDict]]
    phone_number_configs: NotRequired[list[PhoneNumberConfigAmazonConnectServiceUsersApiDict]]
    persistent_connection_configs: NotRequired[list[PersistentConnectionConfigDict]]
    voice_enhancement_configs: NotRequired[list[VoiceEnhancementConfigDict]]
    tags: NotRequired[dict[str, str]]
