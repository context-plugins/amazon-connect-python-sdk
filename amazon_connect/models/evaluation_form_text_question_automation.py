from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_question_automation_answer_source import (
    EvaluationFormQuestionAutomationAnswerSource,
    EvaluationFormQuestionAutomationAnswerSourceDict,
)


class EvaluationFormTextQuestionAutomation(SdkBaseModel):
    answer_source: Optional[EvaluationFormQuestionAutomationAnswerSource] = Field(default=UNSET, alias="AnswerSource")


class EvaluationFormTextQuestionAutomationDict(TypedDict):
    answer_source: NotRequired[EvaluationFormQuestionAutomationAnswerSourceDict]
