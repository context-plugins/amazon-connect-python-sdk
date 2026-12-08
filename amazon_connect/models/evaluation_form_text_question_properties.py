from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_text_question_automation import (
    EvaluationFormTextQuestionAutomation,
    EvaluationFormTextQuestionAutomationDict,
)


class EvaluationFormTextQuestionProperties(SdkBaseModel):
    automation: Optional[EvaluationFormTextQuestionAutomation] = Field(default=UNSET, alias="Automation")


class EvaluationFormTextQuestionPropertiesDict(TypedDict):
    automation: NotRequired[EvaluationFormTextQuestionAutomationDict]
