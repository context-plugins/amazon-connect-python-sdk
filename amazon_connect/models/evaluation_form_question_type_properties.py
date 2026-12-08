from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_multi_select_question_properties import (
    EvaluationFormMultiSelectQuestionProperties,
    EvaluationFormMultiSelectQuestionPropertiesDict,
)
from .evaluation_form_numeric_question_properties import (
    EvaluationFormNumericQuestionProperties,
    EvaluationFormNumericQuestionPropertiesDict,
)
from .evaluation_form_single_select_question_properties import (
    EvaluationFormSingleSelectQuestionProperties,
    EvaluationFormSingleSelectQuestionPropertiesDict,
)
from .evaluation_form_text_question_properties import (
    EvaluationFormTextQuestionProperties,
    EvaluationFormTextQuestionPropertiesDict,
)


class EvaluationFormQuestionTypeProperties(SdkBaseModel):
    """Exactly one member is set."""

    numeric: Optional[EvaluationFormNumericQuestionProperties] = Field(default=UNSET, alias="Numeric")
    single_select: Optional[EvaluationFormSingleSelectQuestionProperties] = Field(default=UNSET, alias="SingleSelect")
    text: Optional[EvaluationFormTextQuestionProperties] = Field(default=UNSET, alias="Text")
    multi_select: Optional[EvaluationFormMultiSelectQuestionProperties] = Field(default=UNSET, alias="MultiSelect")


class EvaluationFormQuestionTypePropertiesDict(TypedDict):
    numeric: NotRequired[EvaluationFormNumericQuestionPropertiesDict]
    single_select: NotRequired[EvaluationFormSingleSelectQuestionPropertiesDict]
    text: NotRequired[EvaluationFormTextQuestionPropertiesDict]
    multi_select: NotRequired[EvaluationFormMultiSelectQuestionPropertiesDict]
