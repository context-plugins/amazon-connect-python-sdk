from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubmitAutoEvaluationActionDefinition(SdkBaseModel):
    evaluation_form_id: str = Field(alias="EvaluationFormId")
    """The identifier of the auto-evaluation enabled form."""


class SubmitAutoEvaluationActionDefinitionDict(TypedDict):
    evaluation_form_id: str
