from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .communication_time_config import CommunicationTimeConfig, CommunicationTimeConfigDict


class V2CampaignsCommunicationTimeRequest(SdkBaseModel):
    communication_time_config: CommunicationTimeConfig = Field(alias="communicationTimeConfig")


class V2CampaignsCommunicationTimeRequestDict(TypedDict):
    communication_time_config: CommunicationTimeConfigDict
