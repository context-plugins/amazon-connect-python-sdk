from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_reason_upload_job_item import StatusReasonUploadJobItemOrStr
from .enums.status_upload_job_item import StatusUploadJobItemOrStr


class UploadJobItem(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The unique identifier of the upload job."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The name of the upload job."""

    status: Optional[StatusUploadJobItemOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the upload job."""

    status_reason: Optional[StatusReasonUploadJobItemOrStr] = Field(default=UNSET, alias="StatusReason")
    """The reason for the current status of the upload job."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the upload job was created."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CompletedAt")
    """The timestamp when the upload job was completed."""

    data_expiry: Optional[int] = Field(default=UNSET, alias="DataExpiry")
    """The expiry duration for the profiles ingested with the upload job."""


class UploadJobItemDict(TypedDict):
    job_id: NotRequired[str]
    display_name: NotRequired[str]
    status: NotRequired[StatusUploadJobItemOrStr]
    status_reason: NotRequired[StatusReasonUploadJobItemOrStr]
    created_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    data_expiry: NotRequired[int]
