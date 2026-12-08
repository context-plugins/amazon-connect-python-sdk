from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServiceException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message."""


class InternalServiceExceptionDict(TypedDict):
    message: NotRequired[str]
