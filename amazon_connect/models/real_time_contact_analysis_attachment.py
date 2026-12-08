from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_real_time_contact_analysis_attachment import StatusRealTimeContactAnalysisAttachmentOrStr


class RealTimeContactAnalysisAttachment(SdkBaseModel):
    attachment_name: str = Field(alias="AttachmentName")
    """A case-sensitive name of the attachment being uploaded. Can be redacted."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """Describes the MIME file type of the attachment. For a list of supported file types, see Feature specifications in
    the Connect Customer Administrator Guide."""

    attachment_id: str = Field(alias="AttachmentId")
    """A unique identifier for the attachment."""

    status: Optional[StatusRealTimeContactAnalysisAttachmentOrStr] = Field(default=UNSET, alias="Status")
    """Status of the attachment."""


class RealTimeContactAnalysisAttachmentDict(TypedDict):
    attachment_name: str
    content_type: NotRequired[str]
    attachment_id: str
    status: NotRequired[StatusRealTimeContactAnalysisAttachmentOrStr]
