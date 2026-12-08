from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VoiceidServiceQuotaExceededExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class VoiceidServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
