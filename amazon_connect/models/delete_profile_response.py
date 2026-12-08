from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteProfileResponse(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message that indicates the delete request is done."""


class DeleteProfileResponseDict(TypedDict):
    message: NotRequired[str]
