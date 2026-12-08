from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .current_metric_data import CurrentMetricData, CurrentMetricDataDict
from .dimensions import Dimensions, DimensionsDict


class CurrentMetricResult(SdkBaseModel):
    dimensions: Optional[Dimensions] = Field(default=UNSET, alias="Dimensions")
    collections: Optional[list[CurrentMetricData]] = Field(default=UNSET, alias="Collections")
    """The set of metrics."""


class CurrentMetricResultDict(TypedDict):
    dimensions: NotRequired[DimensionsDict]
    collections: NotRequired[list[CurrentMetricDataDict]]
