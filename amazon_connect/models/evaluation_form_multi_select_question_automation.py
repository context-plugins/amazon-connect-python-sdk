from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_multi_select_question_automation_option import (
    EvaluationFormMultiSelectQuestionAutomationOption,
    EvaluationFormMultiSelectQuestionAutomationOptionDict,
)
from .evaluation_form_question_automation_answer_source import (
    EvaluationFormQuestionAutomationAnswerSource,
    EvaluationFormQuestionAutomationAnswerSourceDict,
)


class EvaluationFormMultiSelectQuestionAutomation(SdkBaseModel):
    options: Optional[list[EvaluationFormMultiSelectQuestionAutomationOption]] = Field(default=UNSET, alias="Options")
    """Automation options for the multi-select question."""

    default_option_ref_ids: Optional[list[str]] = Field(default=UNSET, alias="DefaultOptionRefIds")
    """Reference IDs of default options."""

    answer_source: Optional[EvaluationFormQuestionAutomationAnswerSource] = Field(default=UNSET, alias="AnswerSource")


class EvaluationFormMultiSelectQuestionAutomationDict(TypedDict):
    options: NotRequired[list[EvaluationFormMultiSelectQuestionAutomationOptionDict]]
    default_option_ref_ids: NotRequired[list[str]]
    answer_source: NotRequired[EvaluationFormQuestionAutomationAnswerSourceDict]
