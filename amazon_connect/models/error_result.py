from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorResult(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The corresponding error message for the error code."""


class ErrorResultDict(TypedDict):
    error_code: NotRequired[str]
    error_message: NotRequired[str]
