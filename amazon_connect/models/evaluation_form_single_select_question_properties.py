from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.display_as import DisplayAsOrStr
from .evaluation_form_single_select_question_automation import (
    EvaluationFormSingleSelectQuestionAutomation,
    EvaluationFormSingleSelectQuestionAutomationDict,
)
from .evaluation_form_single_select_question_option import (
    EvaluationFormSingleSelectQuestionOption,
    EvaluationFormSingleSelectQuestionOptionDict,
)


class EvaluationFormSingleSelectQuestionProperties(SdkBaseModel):
    options: list[EvaluationFormSingleSelectQuestionOption] = Field(alias="Options")
    """The answer options of the single select question."""

    display_as: Optional[DisplayAsOrStr] = Field(default=UNSET, alias="DisplayAs")
    """The display mode of the single select question."""

    automation: Optional[EvaluationFormSingleSelectQuestionAutomation] = Field(default=UNSET, alias="Automation")


class EvaluationFormSingleSelectQuestionPropertiesDict(TypedDict):
    options: list[EvaluationFormSingleSelectQuestionOptionDict]
    display_as: NotRequired[DisplayAsOrStr]
    automation: NotRequired[EvaluationFormSingleSelectQuestionAutomationDict]
