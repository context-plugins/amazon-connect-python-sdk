from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldError(SdkBaseModel):
    id: str
    """The field identifier that caused the error."""

    error_code: str = Field(alias="errorCode")
    """The error code from getting a field."""

    message: Optional[str] = UNSET
    """The error message from getting a field."""


class FieldErrorDict(TypedDict):
    id: str
    error_code: str
    message: NotRequired[str]
