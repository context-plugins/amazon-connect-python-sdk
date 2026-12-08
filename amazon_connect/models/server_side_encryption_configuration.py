from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServerSideEncryptionConfiguration(SdkBaseModel):
    kms_key_id: str = Field(alias="KmsKeyId")
    """The identifier of the KMS key to use to encrypt data stored by Voice ID. Voice ID doesn't support asymmetric
    customer managed keys."""


class ServerSideEncryptionConfigurationDict(TypedDict):
    kms_key_id: str
