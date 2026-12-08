from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_config import EncryptionConfig, EncryptionConfigDict


class S3Config(SdkBaseModel):
    bucket_name: str = Field(alias="BucketName")
    """The S3 bucket name."""

    bucket_prefix: str = Field(alias="BucketPrefix")
    """The S3 bucket prefix."""

    encryption_config: Optional[EncryptionConfig] = Field(default=UNSET, alias="EncryptionConfig")


class S3ConfigDict(TypedDict):
    bucket_name: str
    bucket_prefix: str
    encryption_config: NotRequired[EncryptionConfigDict]
