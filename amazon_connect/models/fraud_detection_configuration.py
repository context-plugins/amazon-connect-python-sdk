from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FraudDetectionConfiguration(SdkBaseModel):
    risk_threshold: Optional[int] = Field(default=UNSET, alias="RiskThreshold")
    """Threshold value for determining whether the speaker is a fraudster. If the detected risk score calculated by
    Voice ID is higher than the threshold, the speaker is considered a fraudster."""

    watchlist_id: Optional[str] = Field(default=UNSET, alias="WatchlistId")
    """The identifier of the watchlist against which fraud detection is performed."""


class FraudDetectionConfigurationDict(TypedDict):
    risk_threshold: NotRequired[int]
    watchlist_id: NotRequired[str]
