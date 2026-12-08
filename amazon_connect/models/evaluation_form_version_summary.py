from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_evaluation_form_version_summary import StatusEvaluationFormVersionSummaryOrStr


class EvaluationFormVersionSummary(SdkBaseModel):
    evaluation_form_arn: str = Field(alias="EvaluationFormArn")
    """The Amazon Resource Name (ARN) for the evaluation form resource."""

    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """A version of the evaluation form."""

    locked: bool = Field(alias="Locked")
    """The flag indicating whether the evaluation form is locked for changes."""

    status: StatusEvaluationFormVersionSummaryOrStr = Field(alias="Status")
    """The status of the evaluation form."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp for when the evaluation form was created."""

    created_by: str = Field(alias="CreatedBy")
    """The Amazon Resource Name (ARN) of the user who created the evaluation form."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp for when the evaluation form was last updated."""

    last_modified_by: str = Field(alias="LastModifiedBy")
    """The Amazon Resource Name (ARN) of the user who last updated the evaluation form."""


class EvaluationFormVersionSummaryDict(TypedDict):
    evaluation_form_arn: str
    evaluation_form_id: str
    evaluation_form_version: int
    locked: bool
    status: StatusEvaluationFormVersionSummaryOrStr
    created_time: RFC3339DateTime
    created_by: str
    last_modified_time: RFC3339DateTime
    last_modified_by: str
