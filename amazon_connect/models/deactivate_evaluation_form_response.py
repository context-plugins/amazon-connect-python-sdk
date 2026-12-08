from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeactivateEvaluationFormResponse(SdkBaseModel):
    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_arn: str = Field(alias="EvaluationFormArn")
    """The Amazon Resource Name (ARN) for the evaluation form resource."""

    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """The version of the deactivated evaluation form resource."""


class DeactivateEvaluationFormResponseDict(TypedDict):
    evaluation_form_id: str
    evaluation_form_arn: str
    evaluation_form_version: int
