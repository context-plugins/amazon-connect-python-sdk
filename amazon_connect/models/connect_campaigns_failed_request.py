from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectCampaignsFailedRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    id: Optional[str] = UNSET
    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")


class ConnectCampaignsFailedRequestDict(TypedDict):
    client_token: NotRequired[str]
    id: NotRequired[str]
    failure_code: NotRequired[str]
