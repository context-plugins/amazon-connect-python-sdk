from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_question_automation_answer_source import (
    EvaluationFormQuestionAutomationAnswerSource,
    EvaluationFormQuestionAutomationAnswerSourceDict,
)
from .evaluation_form_single_select_question_automation_option import (
    EvaluationFormSingleSelectQuestionAutomationOption,
    EvaluationFormSingleSelectQuestionAutomationOptionDict,
)


class EvaluationFormSingleSelectQuestionAutomation(SdkBaseModel):
    options: Optional[list[EvaluationFormSingleSelectQuestionAutomationOption]] = Field(default=UNSET, alias="Options")
    """The automation options of the single select question."""

    default_option_ref_id: Optional[str] = Field(default=UNSET, alias="DefaultOptionRefId")
    """The identifier of the default answer option, when none of the automation options match the criteria."""

    answer_source: Optional[EvaluationFormQuestionAutomationAnswerSource] = Field(default=UNSET, alias="AnswerSource")


class EvaluationFormSingleSelectQuestionAutomationDict(TypedDict):
    options: NotRequired[list[EvaluationFormSingleSelectQuestionAutomationOptionDict]]
    default_option_ref_id: NotRequired[str]
    answer_source: NotRequired[EvaluationFormQuestionAutomationAnswerSourceDict]
