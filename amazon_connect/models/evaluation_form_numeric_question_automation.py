from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_question_automation_answer_source import (
    EvaluationFormQuestionAutomationAnswerSource,
    EvaluationFormQuestionAutomationAnswerSourceDict,
)
from .numeric_question_property_value_automation import (
    NumericQuestionPropertyValueAutomation,
    NumericQuestionPropertyValueAutomationDict,
)


class EvaluationFormNumericQuestionAutomation(SdkBaseModel):
    """Exactly one member is set."""

    property_value: Optional[NumericQuestionPropertyValueAutomation] = Field(default=UNSET, alias="PropertyValue")
    answer_source: Optional[EvaluationFormQuestionAutomationAnswerSource] = Field(default=UNSET, alias="AnswerSource")


class EvaluationFormNumericQuestionAutomationDict(TypedDict):
    property_value: NotRequired[NumericQuestionPropertyValueAutomationDict]
    answer_source: NotRequired[EvaluationFormQuestionAutomationAnswerSourceDict]
