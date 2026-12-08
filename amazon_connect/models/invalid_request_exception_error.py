from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invalid_request_exception_reason import InvalidRequestExceptionReason, InvalidRequestExceptionReasonDict


class InvalidRequestExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message about the request."""

    reason: Optional[InvalidRequestExceptionReason] = Field(default=UNSET, alias="Reason")
    """Exactly one member is set."""


class InvalidRequestExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[InvalidRequestExceptionReasonDict]
