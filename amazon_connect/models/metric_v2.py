from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_filter_v2 import MetricFilterV2, MetricFilterV2Dict
from .threshold_v2 import ThresholdV2, ThresholdV2Dict


class MetricV2(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the metric."""

    threshold: Optional[list[ThresholdV2]] = Field(default=UNSET, alias="Threshold")
    """Contains information about the threshold for service level metrics."""

    metric_id: Optional[str] = Field(default=UNSET, alias="MetricId")
    """Historical metrics or custom metrics can be referenced via this field. This field is a valid Connect Customer Arn
    or a UUID"""

    metric_filters: Optional[list[MetricFilterV2]] = Field(default=UNSET, alias="MetricFilters")
    """Contains the filters to be used when returning data."""


class MetricV2Dict(TypedDict):
    name: NotRequired[str]
    threshold: NotRequired[list[ThresholdV2Dict]]
    metric_id: NotRequired[str]
    metric_filters: NotRequired[list[MetricFilterV2Dict]]
