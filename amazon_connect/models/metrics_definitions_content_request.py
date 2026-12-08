from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.positive_trend_indicator import PositiveTrendIndicatorOrStr
from .enums.unit_amazon_connect_service_content_api import UnitAmazonConnectServiceContentApiOrStr
from .metric_calculation import MetricCalculation, MetricCalculationDict


class MetricsDefinitionsContentRequest(SdkBaseModel):
    metric_calculation: Optional[MetricCalculation] = Field(default=UNSET, alias="MetricCalculation")
    unit: Optional[UnitAmazonConnectServiceContentApiOrStr] = Field(default=UNSET, alias="Unit")
    """The updated display unit for the metric."""

    positive_trend_indicator: Optional[PositiveTrendIndicatorOrStr] = Field(
        default=UNSET, alias="PositiveTrendIndicator"
    )
    """How an increase in the metric value should be interpreted. Valid values: POSITIVE, NEUTRAL, NEGATIVE."""


class MetricsDefinitionsContentRequestDict(TypedDict):
    metric_calculation: NotRequired[MetricCalculationDict]
    unit: NotRequired[UnitAmazonConnectServiceContentApiOrStr]
    positive_trend_indicator: NotRequired[PositiveTrendIndicatorOrStr]
