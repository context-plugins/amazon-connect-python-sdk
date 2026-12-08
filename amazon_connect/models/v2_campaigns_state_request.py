from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2CampaignsStateRequest(SdkBaseModel):
    campaign_ids: list[str] = Field(alias="campaignIds")


class V2CampaignsStateRequestDict(TypedDict):
    campaign_ids: list[str]
