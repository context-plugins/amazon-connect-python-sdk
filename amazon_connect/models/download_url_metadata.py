from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DownloadUrlMetadata(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """A pre-signed URL that should be used to download the attached file."""

    url_expiry: Optional[str] = Field(default=UNSET, alias="UrlExpiry")
    """The expiration time of the URL in ISO timestamp. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For
    example, 2019-11-08T02:41:28.172Z."""


class DownloadUrlMetadataDict(TypedDict):
    url: NotRequired[str]
    url_expiry: NotRequired[str]
