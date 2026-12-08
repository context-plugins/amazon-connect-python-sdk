from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_contact_evaluation import StatusContactEvaluationOrStr


class ContactEvaluation(SdkBaseModel):
    form_id: Optional[str] = Field(default=UNSET, alias="FormId")
    """The FormId of the contact evaluation."""

    evaluation_arn: Optional[str] = Field(default=UNSET, alias="EvaluationArn")
    """The Amazon Resource Name for the evaluation form. It is always present."""

    status: Optional[StatusContactEvaluationOrStr] = Field(default=UNSET, alias="Status")
    """The status of the evaluation."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """The date and time when the evaluation was started, in UTC time."""

    end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTimestamp")
    """The date and time when the evaluation was submitted, in UTC time."""

    delete_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeleteTimestamp")
    """The date and time when the evaluation was deleted, in UTC time."""

    export_location: Optional[str] = Field(default=UNSET, alias="ExportLocation")
    """The path where evaluation was exported."""


class ContactEvaluationDict(TypedDict):
    form_id: NotRequired[str]
    evaluation_arn: NotRequired[str]
    status: NotRequired[StatusContactEvaluationOrStr]
    start_timestamp: NotRequired[RFC3339DateTime]
    end_timestamp: NotRequired[RFC3339DateTime]
    delete_timestamp: NotRequired[RFC3339DateTime]
    export_location: NotRequired[str]
