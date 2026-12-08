from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantStartAttachmentUploadRequest(SdkBaseModel):
    content_type: str = Field(alias="ContentType")
    """Describes the MIME file type of the attachment. For a list of supported file types, see Feature specifications in
    the Amazon Connect Administrator Guide."""

    attachment_size_in_bytes: int = Field(alias="AttachmentSizeInBytes")
    """The size of the attachment in bytes."""

    attachment_name: str = Field(alias="AttachmentName")
    """A case-sensitive name of the attachment being uploaded."""

    client_token: str = Field(alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ParticipantStartAttachmentUploadRequestDict(TypedDict):
    content_type: str
    attachment_size_in_bytes: int
    attachment_name: str
    client_token: str
