from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_question import EvaluationFormQuestion, EvaluationFormQuestionDict
from .evaluation_form_section import EvaluationFormSection, EvaluationFormSectionDict


class EvaluationFormItem(SdkBaseModel):
    """Exactly one member is set."""

    section: Optional[EvaluationFormSection] = Field(default=UNSET, alias="Section")
    question: Optional[EvaluationFormQuestion] = Field(default=UNSET, alias="Question")


class EvaluationFormItemDict(TypedDict):
    section: NotRequired[EvaluationFormSectionDict]
    question: NotRequired[EvaluationFormQuestionDict]
