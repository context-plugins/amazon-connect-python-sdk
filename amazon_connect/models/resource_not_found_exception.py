from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message about the resource."""


class ResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
