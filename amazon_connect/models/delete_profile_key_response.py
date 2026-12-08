from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteProfileKeyResponse(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message that indicates the delete request is done."""


class DeleteProfileKeyResponseDict(TypedDict):
    message: NotRequired[str]
