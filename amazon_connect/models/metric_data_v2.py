from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_v2 import MetricV2, MetricV2Dict


class MetricDataV2(SdkBaseModel):
    metric: Optional[MetricV2] = Field(default=UNSET, alias="Metric")
    value: Optional[float] = Field(default=UNSET, alias="Value")
    """The corresponding value of the metric returned in the response."""


class MetricDataV2Dict(TypedDict):
    metric: NotRequired[MetricV2Dict]
    value: NotRequired[float]
