from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_evaluation_details import AutoEvaluationDetails, AutoEvaluationDetailsDict
from .evaluation_acknowledgement import EvaluationAcknowledgement, EvaluationAcknowledgementDict
from .evaluation_contact_participant import EvaluationContactParticipant, EvaluationContactParticipantDict
from .evaluation_review_metadata import EvaluationReviewMetadata, EvaluationReviewMetadataDict
from .evaluation_score import EvaluationScore, EvaluationScoreDict


class EvaluationMetadata(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    evaluator_arn: str = Field(alias="EvaluatorArn")
    """The Amazon Resource Name (ARN) of the user who last updated the evaluation."""

    contact_agent_id: Optional[str] = Field(default=UNSET, alias="ContactAgentId")
    """The identifier of the agent who performed the contact."""

    calibration_session_id: Optional[str] = Field(default=UNSET, alias="CalibrationSessionId")
    """The calibration session ID that this evaluation belongs to."""

    score: Optional[EvaluationScore] = Field(default=UNSET, alias="Score")
    auto_evaluation: Optional[AutoEvaluationDetails] = Field(default=UNSET, alias="AutoEvaluation")
    acknowledgement: Optional[EvaluationAcknowledgement] = Field(default=UNSET, alias="Acknowledgement")
    review: Optional[EvaluationReviewMetadata] = Field(default=UNSET, alias="Review")
    contact_participant: Optional[EvaluationContactParticipant] = Field(default=UNSET, alias="ContactParticipant")
    sampling_job_id: Optional[str] = Field(default=UNSET, alias="SamplingJobId")
    """Identifier of the sampling job."""


class EvaluationMetadataDict(TypedDict):
    contact_id: str
    evaluator_arn: str
    contact_agent_id: NotRequired[str]
    calibration_session_id: NotRequired[str]
    score: NotRequired[EvaluationScoreDict]
    auto_evaluation: NotRequired[AutoEvaluationDetailsDict]
    acknowledgement: NotRequired[EvaluationAcknowledgementDict]
    review: NotRequired[EvaluationReviewMetadataDict]
    contact_participant: NotRequired[EvaluationContactParticipantDict]
    sampling_job_id: NotRequired[str]
