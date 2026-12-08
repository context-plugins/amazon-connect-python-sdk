from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationFormsDeactivateRequest(SdkBaseModel):
    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """A version of the evaluation form. If the version property is not provided, the latest version of the evaluation
    form is deactivated."""


class EvaluationFormsDeactivateRequestDict(TypedDict):
    evaluation_form_version: int
