from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnrollmentJobFraudDetectionConfig(SdkBaseModel):
    fraud_detection_action: Optional[str] = Field(default=UNSET, alias="FraudDetectionAction")
    """The action to take when the given speaker is flagged by the fraud detection system. The default value is FAIL,
    which fails the speaker enrollment. Changing this value to IGNORE results in the speaker being enrolled even if they
    are flagged by the fraud detection system."""

    risk_threshold: Optional[int] = Field(default=UNSET, alias="RiskThreshold")
    """Threshold value for determining whether the speaker is a high risk to be fraudulent. If the detected risk score
    calculated by Voice ID is greater than or equal to the threshold, the speaker is considered a fraudster."""

    watchlist_ids: Optional[list[str]] = Field(default=UNSET, alias="WatchlistIds")
    """The identifier of watchlists against which fraud detection is performed."""


class EnrollmentJobFraudDetectionConfigDict(TypedDict):
    fraud_detection_action: NotRequired[str]
    risk_threshold: NotRequired[int]
    watchlist_ids: NotRequired[list[str]]
