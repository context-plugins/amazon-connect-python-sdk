from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_answer_data import EvaluationAnswerData, EvaluationAnswerDataDict
from .evaluation_suggested_answer import EvaluationSuggestedAnswer, EvaluationSuggestedAnswerDict


class EvaluationAnswerOutput(SdkBaseModel):
    value: Optional[EvaluationAnswerData] = Field(default=UNSET, alias="Value")
    """Exactly one member is set."""

    system_suggested_value: Optional[EvaluationAnswerData] = Field(default=UNSET, alias="SystemSuggestedValue")
    """Exactly one member is set."""

    suggested_answers: Optional[list[EvaluationSuggestedAnswer]] = Field(default=UNSET, alias="SuggestedAnswers")
    """Automation suggested answers for the questions."""


class EvaluationAnswerOutputDict(TypedDict):
    value: NotRequired[EvaluationAnswerDataDict]
    system_suggested_value: NotRequired[EvaluationAnswerDataDict]
    suggested_answers: NotRequired[list[EvaluationSuggestedAnswerDict]]
