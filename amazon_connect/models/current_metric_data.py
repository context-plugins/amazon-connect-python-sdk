from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .current_metric import CurrentMetric, CurrentMetricDict


class CurrentMetricData(SdkBaseModel):
    metric: Optional[CurrentMetric] = Field(default=UNSET, alias="Metric")
    value: Optional[float] = Field(default=UNSET, alias="Value")
    """The value of the metric."""


class CurrentMetricDataDict(TypedDict):
    metric: NotRequired[CurrentMetricDict]
    value: NotRequired[float]
