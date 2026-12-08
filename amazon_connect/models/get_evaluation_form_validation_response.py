from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_evaluation_form_validation_response import StatusGetEvaluationFormValidationResponseOrStr
from .evaluation_form_validation_finding import EvaluationFormValidationFinding, EvaluationFormValidationFindingDict


class GetEvaluationFormValidationResponse(SdkBaseModel):
    status: StatusGetEvaluationFormValidationResponseOrStr = Field(alias="Status")
    """The current status of the validation process. Valid values: IN_PROGRESS, COMPLETED, FAILED."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """The reason the validation failed. This field is populated only when the status is FAILED."""

    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """A version of the evaluation form."""

    started_time: RFC3339DateTime = Field(alias="StartedTime")
    """The timestamp when the validation process was started."""

    findings: Optional[list[EvaluationFormValidationFinding]] = Field(default=UNSET, alias="Findings")
    """A list of findings from the validation process. Each finding identifies a structural issue or quality improvement
    for the evaluation form, and may include a suggested fix. This field is populated when the status is COMPLETED."""


class GetEvaluationFormValidationResponseDict(TypedDict):
    status: StatusGetEvaluationFormValidationResponseOrStr
    failure_reason: NotRequired[str]
    evaluation_form_id: str
    evaluation_form_version: int
    started_time: RFC3339DateTime
    findings: NotRequired[list[EvaluationFormValidationFindingDict]]
