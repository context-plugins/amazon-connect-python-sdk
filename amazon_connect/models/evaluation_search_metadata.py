from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_evaluation_status_evaluation_summary import AutoEvaluationStatusEvaluationSummaryOrStr
from .enums.contact_participant_role_amazon_connect_service_operations_api import (
    ContactParticipantRoleAmazonConnectServiceOperationsApiOrStr,
)
from .enums.performance_category_amazon_connect_service_operations_api import (
    PerformanceCategoryAmazonConnectServiceOperationsApiOrStr,
)


class EvaluationSearchMetadata(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    evaluator_arn: str = Field(alias="EvaluatorArn")
    """The Amazon Resource Name (ARN) of the person who evaluated the contact."""

    contact_agent_id: Optional[str] = Field(default=UNSET, alias="ContactAgentId")
    """The unique ID of the agent who handled the contact."""

    calibration_session_id: Optional[str] = Field(default=UNSET, alias="CalibrationSessionId")
    """The calibration session ID that this evaluation belongs to."""

    score_percentage: Optional[float] = Field(default=UNSET, alias="ScorePercentage")
    """The total evaluation score expressed as a percentage."""

    score_automatic_fail: Optional[bool] = Field(default=UNSET, alias="ScoreAutomaticFail")
    """The flag that marks the item as automatic fail. If the item or a child item gets an automatic fail answer, this
    flag is true."""

    score_not_applicable: Optional[bool] = Field(default=UNSET, alias="ScoreNotApplicable")
    """The flag to mark the item as not applicable for scoring."""

    auto_evaluation_enabled: Optional[bool] = Field(default=UNSET, alias="AutoEvaluationEnabled")
    """Whether auto-evaluation is enabled."""

    auto_evaluation_status: Optional[AutoEvaluationStatusEvaluationSummaryOrStr] = Field(
        default=UNSET, alias="AutoEvaluationStatus"
    )
    """The status of the contact auto evaluation."""

    acknowledged_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AcknowledgedTime")
    """When the evaluation was acknowledged by the agent."""

    acknowledged_by: Optional[str] = Field(default=UNSET, alias="AcknowledgedBy")
    """The agent who acknowledged the evaluation."""

    acknowledger_comment: Optional[str] = Field(default=UNSET, alias="AcknowledgerComment")
    """The comment from the agent when they acknowledged the evaluation."""

    sampling_job_id: Optional[str] = Field(default=UNSET, alias="SamplingJobId")
    """Identifier of the sampling job."""

    review_id: Optional[str] = Field(default=UNSET, alias="ReviewId")
    """Identifier for the review."""

    contact_participant_role: Optional[ContactParticipantRoleAmazonConnectServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ContactParticipantRole"
    )
    """Role of a contact participant in the evaluation."""

    contact_participant_id: Optional[str] = Field(default=UNSET, alias="ContactParticipantId")
    """Identifier for a contact participant in the evaluation."""

    earned_points: Optional[int] = Field(default=UNSET, alias="EarnedPoints")
    """The points earned for the evaluation."""

    max_base_point: Optional[int] = Field(default=UNSET, alias="MaxBasePoint")
    """The maximum base points possible for the evaluation."""

    performance_category: Optional[PerformanceCategoryAmazonConnectServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="PerformanceCategory"
    )
    """The performance category for the evaluation score."""


class EvaluationSearchMetadataDict(TypedDict):
    contact_id: str
    evaluator_arn: str
    contact_agent_id: NotRequired[str]
    calibration_session_id: NotRequired[str]
    score_percentage: NotRequired[float]
    score_automatic_fail: NotRequired[bool]
    score_not_applicable: NotRequired[bool]
    auto_evaluation_enabled: NotRequired[bool]
    auto_evaluation_status: NotRequired[AutoEvaluationStatusEvaluationSummaryOrStr]
    acknowledged_time: NotRequired[RFC3339DateTime]
    acknowledged_by: NotRequired[str]
    acknowledger_comment: NotRequired[str]
    sampling_job_id: NotRequired[str]
    review_id: NotRequired[str]
    contact_participant_role: NotRequired[ContactParticipantRoleAmazonConnectServiceOperationsApiOrStr]
    contact_participant_id: NotRequired[str]
    earned_points: NotRequired[int]
    max_base_point: NotRequired[int]
    performance_category: NotRequired[PerformanceCategoryAmazonConnectServiceOperationsApiOrStr]
