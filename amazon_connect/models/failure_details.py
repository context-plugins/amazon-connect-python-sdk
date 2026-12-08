from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailureDetails(SdkBaseModel):
    status_code: Optional[int] = Field(default=UNSET, alias="StatusCode")
    """An HTTP status code representing the nature of the error."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A description of the error that caused the batch job failure."""


class FailureDetailsDict(TypedDict):
    status_code: NotRequired[int]
    message: NotRequired[str]
