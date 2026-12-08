from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_campaigns_campaign import ConnectCampaignsCampaign, ConnectCampaignsCampaignDict


class DescribeCampaignResponse(SdkBaseModel):
    campaign: Optional[ConnectCampaignsCampaign] = UNSET


class DescribeCampaignResponseDict(TypedDict):
    campaign: NotRequired[ConnectCampaignsCampaignDict]
