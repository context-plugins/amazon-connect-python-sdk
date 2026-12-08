from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CampaignSummary(SdkBaseModel):
    id: str
    arn: str
    name: str
    connect_instance_id: str = Field(alias="connectInstanceId")


class CampaignSummaryDict(TypedDict):
    id: str
    arn: str
    name: str
    connect_instance_id: str
