from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateEvaluationFormResponse(SdkBaseModel):
    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The unique identifier for the evaluation form."""

    evaluation_form_arn: str = Field(alias="EvaluationFormArn")
    """The Amazon Resource Name (ARN) for the contact evaluation resource."""

    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """The version of the updated evaluation form resource."""


class UpdateEvaluationFormResponseDict(TypedDict):
    evaluation_form_id: str
    evaluation_form_arn: str
    evaluation_form_version: int
