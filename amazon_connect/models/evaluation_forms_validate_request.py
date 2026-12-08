from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationFormsValidateRequest(SdkBaseModel):
    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """The version of the evaluation form to validate."""


class EvaluationFormsValidateRequestDict(TypedDict):
    evaluation_form_version: int
