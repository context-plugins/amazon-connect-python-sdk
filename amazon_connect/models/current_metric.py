from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_current_metric import NameCurrentMetricOrStr
from .enums.unit_amazon_connect_service_metrics_api import UnitAmazonConnectServiceMetricsApiOrStr


class CurrentMetric(SdkBaseModel):
    name: Optional[NameCurrentMetricOrStr] = Field(default=UNSET, alias="Name")
    """The name of the metric."""

    metric_id: Optional[str] = Field(default=UNSET, alias="MetricId")
    """Out of the box current metrics or custom metrics can be referenced via this field. This field is a valid AWS
    Connect Arn or a UUID."""

    unit: Optional[UnitAmazonConnectServiceMetricsApiOrStr] = Field(default=UNSET, alias="Unit")
    """The Unit parameter is not supported for custom metrics. The unit for the metric."""


class CurrentMetricDict(TypedDict):
    name: NotRequired[NameCurrentMetricOrStr]
    metric_id: NotRequired[str]
    unit: NotRequired[UnitAmazonConnectServiceMetricsApiOrStr]
