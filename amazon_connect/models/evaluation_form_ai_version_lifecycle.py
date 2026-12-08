from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_evaluation_form_ai_version_lifecycle import StatusEvaluationFormAiVersionLifecycleOrStr


class EvaluationFormAiVersionLifecycle(SdkBaseModel):
    status: StatusEvaluationFormAiVersionLifecycleOrStr = Field(alias="Status")
    """The status of the AI version. Valid values: Latest - The most recent AI version. Preview - An AI version
    available for preview. Active - An AI version that is currently available. Deprecated - An AI version that is no
    longer recommended for use. Removed - An AI version that is no longer available."""

    start_of_life_time: RFC3339DateTime = Field(alias="StartOfLifeTime")
    """The timestamp for when this AI version became available."""

    end_of_life_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndOfLifeTime")
    """The timestamp when this AI version reaches or reached end of life."""


class EvaluationFormAiVersionLifecycleDict(TypedDict):
    status: StatusEvaluationFormAiVersionLifecycleOrStr
    start_of_life_time: RFC3339DateTime
    end_of_life_time: NotRequired[RFC3339DateTime]
