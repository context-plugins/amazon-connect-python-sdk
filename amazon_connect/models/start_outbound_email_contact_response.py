from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartOutboundEmailContactResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""


class StartOutboundEmailContactResponseDict(TypedDict):
    contact_id: NotRequired[str]
