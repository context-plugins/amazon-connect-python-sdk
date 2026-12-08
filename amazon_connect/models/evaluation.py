from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.evaluation_type import EvaluationTypeOrStr
from .enums.status_draft import StatusDraftOrStr
from .evaluation_answer_output import EvaluationAnswerOutput, EvaluationAnswerOutputDict
from .evaluation_metadata import EvaluationMetadata, EvaluationMetadataDict
from .evaluation_note import EvaluationNote, EvaluationNoteDict
from .evaluation_score import EvaluationScore, EvaluationScoreDict


class Evaluation(SdkBaseModel):
    evaluation_id: str = Field(alias="EvaluationId")
    """A unique identifier for the contact evaluation."""

    evaluation_arn: str = Field(alias="EvaluationArn")
    """The Amazon Resource Name (ARN) for the contact evaluation resource."""

    metadata: EvaluationMetadata = Field(alias="Metadata")
    answers: dict[str, EvaluationAnswerOutput] = Field(alias="Answers")
    """A map of question identifiers to answer value."""

    notes: dict[str, EvaluationNote] = Field(alias="Notes")
    """A map of question identifiers to note value."""

    status: StatusDraftOrStr = Field(alias="Status")
    """The status of the contact evaluation."""

    scores: Optional[dict[str, EvaluationScore]] = Field(default=UNSET, alias="Scores")
    """A map of item (section or question) identifiers to score value."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp for when the evaluation was created."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp for when the evaluation was last updated."""

    evaluation_type: Optional[EvaluationTypeOrStr] = Field(default=UNSET, alias="EvaluationType")
    """Type of the evaluation."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class EvaluationDict(TypedDict):
    evaluation_id: str
    evaluation_arn: str
    metadata: EvaluationMetadataDict
    answers: dict[str, EvaluationAnswerOutputDict]
    notes: dict[str, EvaluationNoteDict]
    status: StatusDraftOrStr
    scores: NotRequired[dict[str, EvaluationScoreDict]]
    created_time: RFC3339DateTime
    last_modified_time: RFC3339DateTime
    evaluation_type: NotRequired[EvaluationTypeOrStr]
    tags: NotRequired[dict[str, str]]
