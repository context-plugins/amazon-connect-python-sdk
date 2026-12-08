from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .source_campaign import SourceCampaign, SourceCampaignDict


class WebNotificationSource(SdkBaseModel):
    source_campaign: SourceCampaign = Field(alias="SourceCampaign")


class WebNotificationSourceDict(TypedDict):
    source_campaign: SourceCampaignDict
