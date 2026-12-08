from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attached_file_service_quota_exceeded_exception_reason import (
    AttachedFileServiceQuotaExceededExceptionReasonOrStr,
)


class ServiceQuotaExceededExceptionReason(SdkBaseModel):
    """Exactly one member is set."""

    attached_file_service_quota_exceeded_exception_reason: Optional[
        AttachedFileServiceQuotaExceededExceptionReasonOrStr
    ] = Field(default=UNSET, alias="AttachedFileServiceQuotaExceededExceptionReason")
    """Total file size of all files or total number of files exceeds the service quota"""


class ServiceQuotaExceededExceptionReasonDict(TypedDict):
    attached_file_service_quota_exceeded_exception_reason: NotRequired[
        AttachedFileServiceQuotaExceededExceptionReasonOrStr
    ]
