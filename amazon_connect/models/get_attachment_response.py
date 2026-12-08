from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAttachmentResponse(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """This is the pre-signed URL that can be used for uploading the file to Amazon S3 when used in response to
    StartAttachmentUpload."""

    url_expiry: Optional[str] = Field(default=UNSET, alias="UrlExpiry")
    """The expiration time of the URL in ISO timestamp. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For
    example, 2019-11-08T02:41:28.172Z."""

    attachment_size_in_bytes: int = Field(alias="AttachmentSizeInBytes")
    """The size of the attachment in bytes."""


class GetAttachmentResponseDict(TypedDict):
    url: NotRequired[str]
    url_expiry: NotRequired[str]
    attachment_size_in_bytes: int
