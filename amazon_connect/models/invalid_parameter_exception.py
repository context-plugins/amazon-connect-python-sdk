from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message about the parameters."""


class InvalidParameterExceptionDict(TypedDict):
    message: NotRequired[str]
