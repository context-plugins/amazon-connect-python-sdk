from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_data_v2 import MetricDataV2, MetricDataV2Dict
from .metric_interval import MetricInterval, MetricIntervalDict


class MetricResultV2(SdkBaseModel):
    dimensions: Optional[dict[str, str]] = Field(default=UNSET, alias="Dimensions")
    """The dimension for the metrics."""

    metric_interval: Optional[MetricInterval] = Field(default=UNSET, alias="MetricInterval")
    collections: Optional[list[MetricDataV2]] = Field(default=UNSET, alias="Collections")
    """The set of metrics."""


class MetricResultV2Dict(TypedDict):
    dimensions: NotRequired[dict[str, str]]
    metric_interval: NotRequired[MetricIntervalDict]
    collections: NotRequired[list[MetricDataV2Dict]]
