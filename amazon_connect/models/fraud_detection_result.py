from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .fraud_detection_configuration import FraudDetectionConfiguration, FraudDetectionConfigurationDict
from .fraud_risk_details import FraudRiskDetails, FraudRiskDetailsDict


class FraudDetectionResult(SdkBaseModel):
    fraud_detection_result_id: Optional[str] = Field(default=UNSET, alias="FraudDetectionResultId")
    """The unique identifier for this fraud detection result. Given there can be multiple fraud detections for a given
    session, this field helps in identifying if the returned result is from previous streaming activity or a new result.
    Note that in the absence of any new streaming activity or risk threshold changes, Voice ID always returns cached
    Fraud Detection result for this API."""

    audio_aggregation_started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AudioAggregationStartedAt")
    """A timestamp of when audio aggregation started for this fraud detection result."""

    audio_aggregation_ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AudioAggregationEndedAt")
    """A timestamp of when audio aggregation ended for this fraud detection result."""

    configuration: Optional[FraudDetectionConfiguration] = Field(default=UNSET, alias="Configuration")
    decision: Optional[str] = Field(default=UNSET, alias="Decision")
    """The fraud detection decision produced by Voice ID, processed against the current session state and streamed audio
    of the speaker."""

    reasons: Optional[list[str]] = Field(default=UNSET, alias="Reasons")
    """The reason speaker was flagged by the fraud detection system. This is only be populated if fraud detection
    Decision is HIGH_RISK, and the following possible values: KNOWN_FRAUDSTER and VOICE_SPOOFING."""

    risk_details: Optional[FraudRiskDetails] = Field(default=UNSET, alias="RiskDetails")


class FraudDetectionResultDict(TypedDict):
    fraud_detection_result_id: NotRequired[str]
    audio_aggregation_started_at: NotRequired[RFC3339DateTime]
    audio_aggregation_ended_at: NotRequired[RFC3339DateTime]
    configuration: NotRequired[FraudDetectionConfigurationDict]
    decision: NotRequired[str]
    reasons: NotRequired[list[str]]
    risk_details: NotRequired[FraudRiskDetailsDict]
