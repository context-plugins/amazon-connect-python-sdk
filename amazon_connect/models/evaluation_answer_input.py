from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_answer_data import EvaluationAnswerData, EvaluationAnswerDataDict


class EvaluationAnswerInput(SdkBaseModel):
    value: Optional[EvaluationAnswerData] = Field(default=UNSET, alias="Value")
    """Exactly one member is set."""


class EvaluationAnswerInputDict(TypedDict):
    value: NotRequired[EvaluationAnswerDataDict]
