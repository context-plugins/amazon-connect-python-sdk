from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_reason_code import FailureReasonCodeOrStr


class FailedRequest(SdkBaseModel):
    request_identifier: Optional[str] = Field(default=UNSET, alias="RequestIdentifier")
    """Request identifier provided in the API call in the ContactDataRequest to create a contact."""

    failure_reason_code: Optional[FailureReasonCodeOrStr] = Field(default=UNSET, alias="FailureReasonCode")
    """Reason code for the failure."""

    failure_reason_message: Optional[str] = Field(default=UNSET, alias="FailureReasonMessage")
    """Why the request to create a contact failed."""


class FailedRequestDict(TypedDict):
    request_identifier: NotRequired[str]
    failure_reason_code: NotRequired[FailureReasonCodeOrStr]
    failure_reason_message: NotRequired[str]
