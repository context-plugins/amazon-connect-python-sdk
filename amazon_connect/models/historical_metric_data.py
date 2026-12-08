from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .historical_metric import HistoricalMetric, HistoricalMetricDict


class HistoricalMetricData(SdkBaseModel):
    metric: Optional[HistoricalMetric] = Field(default=UNSET, alias="Metric")
    value: Optional[float] = Field(default=UNSET, alias="Value")
    """The value of the metric."""


class HistoricalMetricDataDict(TypedDict):
    metric: NotRequired[HistoricalMetricDict]
    value: NotRequired[float]
