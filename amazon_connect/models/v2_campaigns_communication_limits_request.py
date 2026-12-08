from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .communication_limits_config import CommunicationLimitsConfig, CommunicationLimitsConfigDict


class V2CampaignsCommunicationLimitsRequest(SdkBaseModel):
    communication_limits_override: CommunicationLimitsConfig = Field(alias="communicationLimitsOverride")


class V2CampaignsCommunicationLimitsRequestDict(TypedDict):
    communication_limits_override: CommunicationLimitsConfigDict
