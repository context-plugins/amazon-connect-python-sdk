from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KnownFraudsterRisk(SdkBaseModel):
    risk_score: int = Field(alias="RiskScore")
    """The score indicating the likelihood the speaker is a known fraudster."""

    generated_fraudster_id: Optional[str] = Field(default=UNSET, alias="GeneratedFraudsterId")
    """The identifier of the fraudster that is the closest match to the speaker. If there are no fraudsters registered
    in a given domain, or if there are no fraudsters with a non-zero RiskScore, this value is null."""


class KnownFraudsterRiskDict(TypedDict):
    risk_score: int
    generated_fraudster_id: NotRequired[str]
