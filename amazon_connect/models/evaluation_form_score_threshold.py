from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.performance_category_evaluation_form_score_threshold import (
    PerformanceCategoryEvaluationFormScoreThresholdOrStr,
)


class EvaluationFormScoreThreshold(SdkBaseModel):
    performance_category: PerformanceCategoryEvaluationFormScoreThresholdOrStr = Field(alias="PerformanceCategory")
    """The performance category name."""

    min_score_percentage: Optional[float] = Field(default=UNSET, alias="MinScorePercentage")
    """The minimum score percentage for the performance category."""

    max_score_percentage: Optional[float] = Field(default=UNSET, alias="MaxScorePercentage")
    """The maximum score percentage for the performance category."""


class EvaluationFormScoreThresholdDict(TypedDict):
    performance_category: PerformanceCategoryEvaluationFormScoreThresholdOrStr
    min_score_percentage: NotRequired[float]
    max_score_percentage: NotRequired[float]
