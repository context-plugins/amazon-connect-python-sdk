from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .evaluation import Evaluation, EvaluationDict
from .evaluation_form_content import EvaluationFormContent, EvaluationFormContentDict


class DescribeContactEvaluationResponse(SdkBaseModel):
    evaluation: Evaluation = Field(alias="Evaluation")
    evaluation_form: EvaluationFormContent = Field(alias="EvaluationForm")


class DescribeContactEvaluationResponseDict(TypedDict):
    evaluation: EvaluationDict
    evaluation_form: EvaluationFormContentDict
