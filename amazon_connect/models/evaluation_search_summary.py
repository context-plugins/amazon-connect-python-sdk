from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.evaluation_type import EvaluationTypeOrStr
from .enums.status_evaluation_search_summary import StatusEvaluationSearchSummaryOrStr
from .evaluation_search_metadata import EvaluationSearchMetadata, EvaluationSearchMetadataDict


class EvaluationSearchSummary(SdkBaseModel):
    evaluation_id: str = Field(alias="EvaluationId")
    """A unique identifier for the contact evaluation."""

    evaluation_arn: str = Field(alias="EvaluationArn")
    """The Amazon Resource Name (ARN) for the contact evaluation resource."""

    evaluation_form_id: Optional[str] = Field(default=UNSET, alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """A version of the evaluation form."""

    evaluation_form_title: Optional[str] = Field(default=UNSET, alias="EvaluationFormTitle")
    """Title of the evaluation form."""

    metadata: EvaluationSearchMetadata = Field(alias="Metadata")
    status: StatusEvaluationSearchSummaryOrStr = Field(alias="Status")
    """The status of the evaluation."""

    evaluation_type: Optional[EvaluationTypeOrStr] = Field(default=UNSET, alias="EvaluationType")
    """Type of the evaluation."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The date and time when the evaluation was created, in UTC time."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The date and time when the evaluation was modified last time, in UTC time."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class EvaluationSearchSummaryDict(TypedDict):
    evaluation_id: str
    evaluation_arn: str
    evaluation_form_id: NotRequired[str]
    evaluation_form_version: int
    evaluation_form_title: NotRequired[str]
    metadata: EvaluationSearchMetadataDict
    status: StatusEvaluationSearchSummaryOrStr
    evaluation_type: NotRequired[EvaluationTypeOrStr]
    created_time: RFC3339DateTime
    last_modified_time: RFC3339DateTime
    tags: NotRequired[dict[str, str]]
