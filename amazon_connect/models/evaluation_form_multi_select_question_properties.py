from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.display_as_evaluation_form_multi_select_question_properties import (
    DisplayAsEvaluationFormMultiSelectQuestionPropertiesOrStr,
)
from .evaluation_form_multi_select_question_automation import (
    EvaluationFormMultiSelectQuestionAutomation,
    EvaluationFormMultiSelectQuestionAutomationDict,
)
from .evaluation_form_multi_select_question_option import (
    EvaluationFormMultiSelectQuestionOption,
    EvaluationFormMultiSelectQuestionOptionDict,
)


class EvaluationFormMultiSelectQuestionProperties(SdkBaseModel):
    options: list[EvaluationFormMultiSelectQuestionOption] = Field(alias="Options")
    """Options available for this multi-select question."""

    display_as: Optional[DisplayAsEvaluationFormMultiSelectQuestionPropertiesOrStr] = Field(
        default=UNSET, alias="DisplayAs"
    )
    """Display format for the multi-select question."""

    automation: Optional[EvaluationFormMultiSelectQuestionAutomation] = Field(default=UNSET, alias="Automation")


class EvaluationFormMultiSelectQuestionPropertiesDict(TypedDict):
    options: list[EvaluationFormMultiSelectQuestionOptionDict]
    display_as: NotRequired[DisplayAsEvaluationFormMultiSelectQuestionPropertiesOrStr]
    automation: NotRequired[EvaluationFormMultiSelectQuestionAutomationDict]
