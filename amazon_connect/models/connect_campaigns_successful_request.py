from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectCampaignsSuccessfulRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    id: Optional[str] = UNSET


class ConnectCampaignsSuccessfulRequestDict(TypedDict):
    client_token: NotRequired[str]
    id: NotRequired[str]
