from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2CampaignsFlowRequest(SdkBaseModel):
    connect_campaign_flow_arn: str = Field(alias="connectCampaignFlowArn")


class V2CampaignsFlowRequestDict(TypedDict):
    connect_campaign_flow_arn: str
