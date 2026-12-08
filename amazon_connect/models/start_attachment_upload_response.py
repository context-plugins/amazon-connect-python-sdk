from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upload_metadata import UploadMetadata, UploadMetadataDict


class StartAttachmentUploadResponse(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """A unique identifier for the attachment."""

    upload_metadata: Optional[UploadMetadata] = Field(default=UNSET, alias="UploadMetadata")


class StartAttachmentUploadResponseDict(TypedDict):
    attachment_id: NotRequired[str]
    upload_metadata: NotRequired[UploadMetadataDict]
