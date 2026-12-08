from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldOptionError(SdkBaseModel):
    message: str
    """Error message from creating or updating field option."""

    error_code: str = Field(alias="errorCode")
    """Error code from creating or updating field option."""

    value: str
    """The field option value that caused the error."""


class FieldOptionErrorDict(TypedDict):
    message: str
    error_code: str
    value: str
