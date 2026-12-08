from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .evaluation_form import EvaluationForm, EvaluationFormDict


class DescribeEvaluationFormResponse(SdkBaseModel):
    evaluation_form: EvaluationForm = Field(alias="EvaluationForm")


class DescribeEvaluationFormResponseDict(TypedDict):
    evaluation_form: EvaluationFormDict
