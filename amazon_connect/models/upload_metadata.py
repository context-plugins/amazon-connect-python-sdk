from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UploadMetadata(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """This is the pre-signed URL that can be used for uploading the file to Amazon S3 when used in response to
    StartAttachmentUpload."""

    url_expiry: Optional[str] = Field(default=UNSET, alias="UrlExpiry")
    """The expiration time of the URL in ISO timestamp. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For
    example, 2019-11-08T02:41:28.172Z."""

    headers_to_include: Optional[dict[str, str]] = Field(default=UNSET, alias="HeadersToInclude")
    """The headers to be provided while uploading the file to the URL."""


class UploadMetadataDict(TypedDict):
    url: NotRequired[str]
    url_expiry: NotRequired[str]
    headers_to_include: NotRequired[dict[str, str]]
