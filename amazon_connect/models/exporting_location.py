from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_exporting_location import S3ExportingLocation, S3ExportingLocationDict


class ExportingLocation(SdkBaseModel):
    s3_exporting: Optional[S3ExportingLocation] = Field(default=UNSET, alias="S3Exporting")


class ExportingLocationDict(TypedDict):
    s3_exporting: NotRequired[S3ExportingLocationDict]
