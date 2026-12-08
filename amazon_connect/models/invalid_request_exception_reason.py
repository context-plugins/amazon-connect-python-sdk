from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attached_file_invalid_request_exception_reason import AttachedFileInvalidRequestExceptionReasonOrStr


class InvalidRequestExceptionReason(SdkBaseModel):
    """Exactly one member is set."""

    attached_file_invalid_request_exception_reason: Optional[AttachedFileInvalidRequestExceptionReasonOrStr] = Field(
        default=UNSET, alias="AttachedFileInvalidRequestExceptionReason"
    )
    """Reason why the StartAttachedFiledUpload request was invalid."""


class InvalidRequestExceptionReasonDict(TypedDict):
    attached_file_invalid_request_exception_reason: NotRequired[AttachedFileInvalidRequestExceptionReasonOrStr]
