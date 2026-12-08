from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_quota_exceeded_exception_reason import (
    ServiceQuotaExceededExceptionReason,
    ServiceQuotaExceededExceptionReasonDict,
)


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    reason: Optional[ServiceQuotaExceededExceptionReason] = Field(default=UNSET, alias="Reason")
    """Exactly one member is set."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[ServiceQuotaExceededExceptionReasonDict]
