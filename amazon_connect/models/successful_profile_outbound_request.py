from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulProfileOutboundRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    id: Optional[str] = UNSET


class SuccessfulProfileOutboundRequestDict(TypedDict):
    client_token: NotRequired[str]
    id: NotRequired[str]
