from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimensions import Dimensions, DimensionsDict
from .historical_metric_data import HistoricalMetricData, HistoricalMetricDataDict


class HistoricalMetricResult(SdkBaseModel):
    dimensions: Optional[Dimensions] = Field(default=UNSET, alias="Dimensions")
    collections: Optional[list[HistoricalMetricData]] = Field(default=UNSET, alias="Collections")
    """The set of metrics."""


class HistoricalMetricResultDict(TypedDict):
    dimensions: NotRequired[DimensionsDict]
    collections: NotRequired[list[HistoricalMetricDataDict]]
