from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_real_time_contact_analysis_attachment import StatusRealTimeContactAnalysisAttachmentOrStr


class AttachmentItem(SdkBaseModel):
    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """Describes the MIME file type of the attachment. For a list of supported file types, see Feature specifications in
    the Amazon Connect Administrator Guide."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """A unique identifier for the attachment."""

    attachment_name: Optional[str] = Field(default=UNSET, alias="AttachmentName")
    """A case-sensitive name of the attachment being uploaded."""

    status: Optional[StatusRealTimeContactAnalysisAttachmentOrStr] = Field(default=UNSET, alias="Status")
    """Status of the attachment."""


class AttachmentItemDict(TypedDict):
    content_type: NotRequired[str]
    attachment_id: NotRequired[str]
    attachment_name: NotRequired[str]
    status: NotRequired[StatusRealTimeContactAnalysisAttachmentOrStr]
