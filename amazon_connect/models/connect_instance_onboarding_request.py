from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connect_campaigns_encryption_config import ConnectCampaignsEncryptionConfig, ConnectCampaignsEncryptionConfigDict


class ConnectInstanceOnboardingRequest(SdkBaseModel):
    encryption_config: ConnectCampaignsEncryptionConfig = Field(alias="encryptionConfig")


class ConnectInstanceOnboardingRequestDict(TypedDict):
    encryption_config: ConnectCampaignsEncryptionConfigDict
