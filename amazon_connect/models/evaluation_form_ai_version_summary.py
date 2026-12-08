from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .evaluation_form_ai_version_lifecycle import EvaluationFormAiVersionLifecycle, EvaluationFormAiVersionLifecycleDict


class EvaluationFormAiVersionSummary(SdkBaseModel):
    ai_version_name: str = Field(alias="AIVersionName")
    """The name of the AI version."""

    ai_version_lifecycle: EvaluationFormAiVersionLifecycle = Field(alias="AIVersionLifecycle")


class EvaluationFormAiVersionSummaryDict(TypedDict):
    ai_version_name: str
    ai_version_lifecycle: EvaluationFormAiVersionLifecycleDict
