from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_numeric_question_automation import (
    EvaluationFormNumericQuestionAutomation,
    EvaluationFormNumericQuestionAutomationDict,
)
from .evaluation_form_numeric_question_option import (
    EvaluationFormNumericQuestionOption,
    EvaluationFormNumericQuestionOptionDict,
)


class EvaluationFormNumericQuestionProperties(SdkBaseModel):
    min_value: int = Field(alias="MinValue")
    """The minimum answer value."""

    max_value: int = Field(alias="MaxValue")
    """The maximum answer value."""

    options: Optional[list[EvaluationFormNumericQuestionOption]] = Field(default=UNSET, alias="Options")
    """The scoring options of the numeric question."""

    automation: Optional[EvaluationFormNumericQuestionAutomation] = Field(default=UNSET, alias="Automation")
    """Exactly one member is set."""


class EvaluationFormNumericQuestionPropertiesDict(TypedDict):
    min_value: int
    max_value: int
    options: NotRequired[list[EvaluationFormNumericQuestionOptionDict]]
    automation: NotRequired[EvaluationFormNumericQuestionAutomationDict]
