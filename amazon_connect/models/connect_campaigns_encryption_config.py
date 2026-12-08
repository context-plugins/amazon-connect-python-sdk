from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectCampaignsEncryptionConfig(SdkBaseModel):
    enabled: bool
    encryption_type: Optional[str] = Field(default=UNSET, alias="encryptionType")
    key_arn: Optional[str] = Field(default=UNSET, alias="keyArn")


class ConnectCampaignsEncryptionConfigDict(TypedDict):
    enabled: bool
    encryption_type: NotRequired[str]
    key_arn: NotRequired[str]
