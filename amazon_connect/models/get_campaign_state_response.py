from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCampaignStateResponse(SdkBaseModel):
    state: Optional[str] = UNSET


class GetCampaignStateResponseDict(TypedDict):
    state: NotRequired[str]
