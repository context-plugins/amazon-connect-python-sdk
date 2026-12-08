from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_exporting_config import S3ExportingConfig, S3ExportingConfigDict


class ExportingConfig(SdkBaseModel):
    s3_exporting: Optional[S3ExportingConfig] = Field(default=UNSET, alias="S3Exporting")


class ExportingConfigDict(TypedDict):
    s3_exporting: NotRequired[S3ExportingConfigDict]
