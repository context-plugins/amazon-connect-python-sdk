from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DestinationNotAllowedException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message about the outbound calls."""


class DestinationNotAllowedExceptionDict(TypedDict):
    message: NotRequired[str]
