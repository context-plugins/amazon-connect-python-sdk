from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3SourceProperties(SdkBaseModel):
    bucket_name: str = Field(alias="BucketName")
    """The Amazon S3 bucket name where the source files are stored."""

    bucket_prefix: Optional[str] = Field(default=UNSET, alias="BucketPrefix")
    """The object key for the Amazon S3 bucket in which the source files are stored."""


class S3SourcePropertiesDict(TypedDict):
    bucket_name: str
    bucket_prefix: NotRequired[str]
