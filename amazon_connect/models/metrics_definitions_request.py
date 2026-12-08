from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.positive_trend_indicator import PositiveTrendIndicatorOrStr
from .enums.status_metrics_definitions_request import StatusMetricsDefinitionsRequestOrStr
from .enums.unit_integer import UnitIntegerOrStr
from .metric_calculation import MetricCalculation, MetricCalculationDict


class MetricsDefinitionsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the metric."""

    metric_calculation: MetricCalculation = Field(alias="MetricCalculation")
    unit: UnitIntegerOrStr = Field(alias="Unit")
    """The display unit for the metric's data."""

    status: Optional[StatusMetricsDefinitionsRequestOrStr] = Field(default=UNSET, alias="Status")
    """The publish status of the metric. Set to PUBLISHED to make the metric available for use in dashboards and
    reports, or SAVED to keep it in draft state."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the metric."""

    positive_trend_indicator: Optional[PositiveTrendIndicatorOrStr] = Field(
        default=UNSET, alias="PositiveTrendIndicator"
    )
    """How an increase in the metric value should be interpreted. Valid values: POSITIVE, NEUTRAL, NEGATIVE."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class MetricsDefinitionsRequestDict(TypedDict):
    name: str
    metric_calculation: MetricCalculationDict
    unit: UnitIntegerOrStr
    status: NotRequired[StatusMetricsDefinitionsRequestOrStr]
    client_token: NotRequired[str]
    description: NotRequired[str]
    positive_trend_indicator: NotRequired[PositiveTrendIndicatorOrStr]
    tags: NotRequired[dict[str, str]]
