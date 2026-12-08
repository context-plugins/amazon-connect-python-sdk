from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3ExportingConfig(SdkBaseModel):
    s3_bucket_name: str = Field(alias="S3BucketName")
    """The name of the S3 bucket where Identity Resolution Jobs write result files."""

    s3_key_name: Optional[str] = Field(default=UNSET, alias="S3KeyName")
    """The S3 key name of the location where Identity Resolution Jobs write result files."""


class S3ExportingConfigDict(TypedDict):
    s3_bucket_name: str
    s3_key_name: NotRequired[str]
