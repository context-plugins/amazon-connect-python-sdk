from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceQuotaExceededException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ResourceQuotaExceededExceptionDict(TypedDict):
    message: NotRequired[str]
