from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartOutboundChatContactResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of this contact within the Connect Customer instance."""


class StartOutboundChatContactResponseDict(TypedDict):
    contact_id: NotRequired[str]
