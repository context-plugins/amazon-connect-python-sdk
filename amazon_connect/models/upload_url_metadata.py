from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UploadUrlMetadata(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """A pre-signed S3 URL that should be used for uploading the attached file."""

    url_expiry: Optional[str] = Field(default=UNSET, alias="UrlExpiry")
    """The expiration time of the URL in ISO timestamp. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For
    example, 2019-11-08T02:41:28.172Z."""

    headers_to_include: Optional[dict[str, str]] = Field(default=UNSET, alias="HeadersToInclude")
    """A map of headers that should be provided when uploading the attached file."""


class UploadUrlMetadataDict(TypedDict):
    url: NotRequired[str]
    url_expiry: NotRequired[str]
    headers_to_include: NotRequired[dict[str, str]]
