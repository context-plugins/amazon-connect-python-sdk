from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VoiceSpoofingRisk(SdkBaseModel):
    risk_score: int = Field(alias="RiskScore")
    """The score indicating the likelihood of speaker’s voice being spoofed."""


class VoiceSpoofingRiskDict(TypedDict):
    risk_score: int
