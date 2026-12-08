from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisconnectReason(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """A code that indicates how the contact was terminated."""


class DisconnectReasonDict(TypedDict):
    code: NotRequired[str]
