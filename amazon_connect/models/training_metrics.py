from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TrainingMetrics(SdkBaseModel):
    time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Time")
    """The timestamp when these training metrics were recorded."""

    metrics: Optional[dict[str, float]] = Field(default=UNSET, alias="Metrics")
    """A collection of performance metrics and statistics from the training process."""

    recommender_version_name: Optional[str] = Field(default=UNSET, alias="RecommenderVersionName")
    """The name of the recommender version that produced these training metrics."""


class TrainingMetricsDict(TypedDict):
    time: NotRequired[RFC3339DateTime]
    metrics: NotRequired[dict[str, float]]
    recommender_version_name: NotRequired[str]
