from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_amazon_connect_service_storage_config_api import (
    ResourceTypeAmazonConnectServiceStorageConfigApiOrStr,
)
from .instance_storage_config import InstanceStorageConfig, InstanceStorageConfigDict


class InstanceStorageConfigRequest(SdkBaseModel):
    resource_type: ResourceTypeAmazonConnectServiceStorageConfigApiOrStr = Field(alias="ResourceType")
    """A valid resource type. To enable streaming for real-time analysis of contacts, use the following types: For chat
    contacts, use REAL_TIME_CONTACT_ANALYSIS_CHAT_SEGMENTS. For voice contacts, use
    REAL_TIME_CONTACT_ANALYSIS_VOICE_SEGMENTS. REAL_TIME_CONTACT_ANALYSIS_SEGMENTS is deprecated, but it is still
    supported and will apply only to VOICE channel contacts. Use REAL_TIME_CONTACT_ANALYSIS_VOICE_SEGMENTS for voice
    contacts moving forward. If you have previously associated a stream with REAL_TIME_CONTACT_ANALYSIS_SEGMENTS, no
    action is needed to update the stream to REAL_TIME_CONTACT_ANALYSIS_VOI"""

    storage_config: InstanceStorageConfig = Field(alias="StorageConfig")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceStorageConfigRequestDict(TypedDict):
    resource_type: ResourceTypeAmazonConnectServiceStorageConfigApiOrStr
    storage_config: InstanceStorageConfigDict
    client_token: NotRequired[str]
