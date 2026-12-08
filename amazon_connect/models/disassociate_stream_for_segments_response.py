from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateStreamForSegmentsResponse(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A confirmation message indicating the stream was disassociated successfully."""


class DisassociateStreamForSegmentsResponseDict(TypedDict):
    message: NotRequired[str]
