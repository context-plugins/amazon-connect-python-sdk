from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantCompleteAttachmentUploadRequest(SdkBaseModel):
    attachment_ids: list[str] = Field(alias="AttachmentIds")
    """A list of unique identifiers for the attachments."""

    client_token: str = Field(alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ParticipantCompleteAttachmentUploadRequestDict(TypedDict):
    attachment_ids: list[str]
    client_token: str
