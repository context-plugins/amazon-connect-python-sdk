from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_evaluation_status_evaluation_summary import AutoEvaluationStatusEvaluationSummaryOrStr
from .enums.evaluation_type import EvaluationTypeOrStr
from .enums.status_draft import StatusDraftOrStr
from .evaluation_acknowledgement_summary import EvaluationAcknowledgementSummary, EvaluationAcknowledgementSummaryDict
from .evaluation_contact_participant import EvaluationContactParticipant, EvaluationContactParticipantDict
from .evaluation_score import EvaluationScore, EvaluationScoreDict


class EvaluationSummary(SdkBaseModel):
    evaluation_id: str = Field(alias="EvaluationId")
    """A unique identifier for the contact evaluation."""

    evaluation_arn: str = Field(alias="EvaluationArn")
    """The Amazon Resource Name (ARN) for the contact evaluation resource."""

    evaluation_form_title: str = Field(alias="EvaluationFormTitle")
    """A title of the evaluation form."""

    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    calibration_session_id: Optional[str] = Field(default=UNSET, alias="CalibrationSessionId")
    """The calibration session ID that this evaluation belongs to."""

    status: StatusDraftOrStr = Field(alias="Status")
    """The status of the contact evaluation."""

    auto_evaluation_enabled: Optional[bool] = Field(default=UNSET, alias="AutoEvaluationEnabled")
    """Whether automated evaluation is enabled."""

    auto_evaluation_status: Optional[AutoEvaluationStatusEvaluationSummaryOrStr] = Field(
        default=UNSET, alias="AutoEvaluationStatus"
    )
    """The status of the contact auto evaluation."""

    evaluator_arn: str = Field(alias="EvaluatorArn")
    """The Amazon Resource Name (ARN) of the user who last updated the evaluation."""

    score: Optional[EvaluationScore] = Field(default=UNSET, alias="Score")
    acknowledgement: Optional[EvaluationAcknowledgementSummary] = Field(default=UNSET, alias="Acknowledgement")
    evaluation_type: Optional[EvaluationTypeOrStr] = Field(default=UNSET, alias="EvaluationType")
    """Type of the evaluation."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp for when the evaluation was created."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp for when the evaluation was last updated."""

    contact_participant: Optional[EvaluationContactParticipant] = Field(default=UNSET, alias="ContactParticipant")


class EvaluationSummaryDict(TypedDict):
    evaluation_id: str
    evaluation_arn: str
    evaluation_form_title: str
    evaluation_form_id: str
    calibration_session_id: NotRequired[str]
    status: StatusDraftOrStr
    auto_evaluation_enabled: NotRequired[bool]
    auto_evaluation_status: NotRequired[AutoEvaluationStatusEvaluationSummaryOrStr]
    evaluator_arn: str
    score: NotRequired[EvaluationScoreDict]
    acknowledgement: NotRequired[EvaluationAcknowledgementSummaryDict]
    evaluation_type: NotRequired[EvaluationTypeOrStr]
    created_time: RFC3339DateTime
    last_modified_time: RFC3339DateTime
    contact_participant: NotRequired[EvaluationContactParticipantDict]
