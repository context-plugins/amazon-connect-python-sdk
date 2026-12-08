from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.grouping import GroupingOrStr
from .filters import Filters, FiltersDict
from .historical_metric import HistoricalMetric, HistoricalMetricDict


class MetricsHistoricalRequest(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The timestamp, in UNIX Epoch time format, at which to start the reporting interval for the retrieval of
    historical metrics data. The time must be specified using a multiple of 5 minutes, such as 10:05, 10:10, 10:15. The
    start time cannot be earlier than 24 hours before the time of the request. Historical metrics are available only for
    24 hours."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The timestamp, in UNIX Epoch time format, at which to end the reporting interval for the retrieval of historical
    metrics data. The time must be specified using an interval of 5 minutes, such as 11:00, 11:05, 11:10, and must be
    later than the start time timestamp. The time range between the start and end time must be less than 24 hours."""

    filters: Filters = Field(alias="Filters")
    groupings: Optional[list[GroupingOrStr]] = Field(default=UNSET, alias="Groupings")
    """The grouping applied to the metrics returned. For example, when results are grouped by queue, the metrics
    returned are grouped by queue. The values returned apply to the metrics for each queue rather than aggregated for
    all queues. If no grouping is specified, a summary of metrics for all queues is returned. RoutingStepExpression is
    not a valid filter for GetMetricData and we recommend switching to GetMetricDataV2 for more up-to-date features."""

    historical_metrics: list[HistoricalMetric] = Field(alias="HistoricalMetrics")
    """The metrics to retrieve. Specify the name, unit, and statistic for each metric. The following historical metrics
    are available. For a description of each metric, see Metrics definition in the Connect Customer Administrator Guide.
    This API does not support a contacts incoming metric (there's no CONTACTS_INCOMING metric missing from the
    documented list). ABANDON_TIME Unit: SECONDS Statistic: AVG UI name: Average queue abandon time
    AFTER_CONTACT_WORK_TIME Unit: SECONDS Statistic: AVG UI name: After contact work time API_CONTACTS_HANDLED Unit:
    COUNT Statistic: SUM UI name: API contacts handled AVG"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""


class MetricsHistoricalRequestDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    filters: FiltersDict
    groupings: NotRequired[list[GroupingOrStr]]
    historical_metrics: list[HistoricalMetricDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
