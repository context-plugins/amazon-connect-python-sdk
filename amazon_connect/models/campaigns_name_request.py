from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CampaignsNameRequest(SdkBaseModel):
    name: str


class CampaignsNameRequestDict(TypedDict):
    name: str
