from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_historical_metric import NameHistoricalMetricOrStr
from .enums.statistic_amazon_connect_service_metrics_api import StatisticAmazonConnectServiceMetricsApiOrStr
from .enums.unit_historical_metric import UnitHistoricalMetricOrStr
from .threshold import Threshold, ThresholdDict


class HistoricalMetric(SdkBaseModel):
    name: Optional[NameHistoricalMetricOrStr] = Field(default=UNSET, alias="Name")
    """The name of the metric. Following is a list of each supported metric mapped to the UI name, linked to a detailed
    description in the Connect Customer Administrator Guide. ABANDON_TIME Unit: SECONDS Statistic: AVG UI name: Average
    queue abandon time AFTER_CONTACT_WORK_TIME Unit: SECONDS Statistic: AVG UI name: After contact work time
    API_CONTACTS_HANDLED Unit: COUNT Statistic: SUM UI name: API contacts handled AVG_HOLD_TIME Unit: SECONDS Statistic:
    AVG UI name: Average customer hold time CALLBACK_CONTACTS_HANDLED Unit: COUNT Statistic: SUM UI name: Callback
    contacts handled CONTACTS_ABANDONED Un"""

    threshold: Optional[Threshold] = Field(default=UNSET, alias="Threshold")
    statistic: Optional[StatisticAmazonConnectServiceMetricsApiOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic for the metric."""

    unit: Optional[UnitHistoricalMetricOrStr] = Field(default=UNSET, alias="Unit")
    """The unit for the metric."""


class HistoricalMetricDict(TypedDict):
    name: NotRequired[NameHistoricalMetricOrStr]
    threshold: NotRequired[ThresholdDict]
    statistic: NotRequired[StatisticAmazonConnectServiceMetricsApiOrStr]
    unit: NotRequired[UnitHistoricalMetricOrStr]
