from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.url_content_disposition_amazon_connect_service_participant_api import (
    UrlContentDispositionAmazonConnectServiceParticipantApiOrStr,
)


class ParticipantAttachmentRequest(SdkBaseModel):
    attachment_id: str = Field(alias="AttachmentId")
    """A unique identifier for the attachment."""

    url_expiry_in_seconds: Optional[int] = Field(default=UNSET, alias="UrlExpiryInSeconds")
    """The expiration time of the URL in ISO timestamp. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For
    example, 2019-11-08T02:41:28.172Z."""

    url_content_disposition: Optional[UrlContentDispositionAmazonConnectServiceParticipantApiOrStr] = Field(
        default=UNSET, alias="UrlContentDisposition"
    )
    """Specifies how a browser handles the file at the pre-signed URL. The following values are valid: INLINE Displays
    the file in the browser. ATTACHMENT Downloads the file. This is the default behavior."""


class ParticipantAttachmentRequestDict(TypedDict):
    attachment_id: str
    url_expiry_in_seconds: NotRequired[int]
    url_content_disposition: NotRequired[UrlContentDispositionAmazonConnectServiceParticipantApiOrStr]
