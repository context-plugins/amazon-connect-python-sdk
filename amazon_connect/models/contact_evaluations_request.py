from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_answer_input import EvaluationAnswerInput, EvaluationAnswerInputDict
from .evaluation_note import EvaluationNote, EvaluationNoteDict
from .evaluator_user_union import EvaluatorUserUnion, EvaluatorUserUnionDict


class ContactEvaluationsRequest(SdkBaseModel):
    answers: Optional[dict[str, EvaluationAnswerInput]] = Field(default=UNSET, alias="Answers")
    """A map of question identifiers to answer value."""

    notes: Optional[dict[str, EvaluationNote]] = Field(default=UNSET, alias="Notes")
    """A map of question identifiers to note value."""

    updated_by: Optional[EvaluatorUserUnion] = Field(default=UNSET, alias="UpdatedBy")
    """Exactly one member is set."""


class ContactEvaluationsRequestDict(TypedDict):
    answers: NotRequired[dict[str, EvaluationAnswerInputDict]]
    notes: NotRequired[dict[str, EvaluationNoteDict]]
    updated_by: NotRequired[EvaluatorUserUnionDict]
