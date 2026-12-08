from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connect_campaigns_encryption_config import ConnectCampaignsEncryptionConfig, ConnectCampaignsEncryptionConfigDict


class InstanceConfig(SdkBaseModel):
    connect_instance_id: str = Field(alias="connectInstanceId")
    service_linked_role_arn: str = Field(alias="serviceLinkedRoleArn")
    encryption_config: ConnectCampaignsEncryptionConfig = Field(alias="encryptionConfig")


class InstanceConfigDict(TypedDict):
    connect_instance_id: str
    service_linked_role_arn: str
    encryption_config: ConnectCampaignsEncryptionConfigDict
