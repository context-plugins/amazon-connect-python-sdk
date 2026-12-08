from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2CampaignsNameRequest(SdkBaseModel):
    name: str


class V2CampaignsNameRequestDict(TypedDict):
    name: str
