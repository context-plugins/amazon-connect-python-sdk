from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationFormsActivateRequest(SdkBaseModel):
    evaluation_form_version: int = Field(alias="EvaluationFormVersion")
    """The version of the evaluation form to activate. If the version property is not provided, the latest version of
    the evaluation form is activated."""


class EvaluationFormsActivateRequestDict(TypedDict):
    evaluation_form_version: int
