from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CampaignsStateRequest(SdkBaseModel):
    campaign_ids: list[str] = Field(alias="campaignIds")


class CampaignsStateRequestDict(TypedDict):
    campaign_ids: list[str]
