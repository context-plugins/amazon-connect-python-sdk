from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .known_fraudster_risk import KnownFraudsterRisk, KnownFraudsterRiskDict
from .voice_spoofing_risk import VoiceSpoofingRisk, VoiceSpoofingRiskDict


class FraudRiskDetails(SdkBaseModel):
    known_fraudster_risk: KnownFraudsterRisk = Field(alias="KnownFraudsterRisk")
    voice_spoofing_risk: VoiceSpoofingRisk = Field(alias="VoiceSpoofingRisk")


class FraudRiskDetailsDict(TypedDict):
    known_fraudster_risk: KnownFraudsterRiskDict
    voice_spoofing_risk: VoiceSpoofingRiskDict
