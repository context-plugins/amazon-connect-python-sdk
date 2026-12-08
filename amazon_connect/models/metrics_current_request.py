from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .current_metric import CurrentMetric, CurrentMetricDict
from .current_metric_sort_criteria import CurrentMetricSortCriteria, CurrentMetricSortCriteriaDict
from .enums.grouping import GroupingOrStr
from .filters import Filters, FiltersDict


class MetricsCurrentRequest(SdkBaseModel):
    filters: Filters = Field(alias="Filters")
    groupings: Optional[list[GroupingOrStr]] = Field(default=UNSET, alias="Groupings")
    """Defines the level of aggregation for metrics data by a dimension(s). Its similar to sorting items into buckets
    based on a common characteristic, then counting or calculating something for each bucket. For example, when grouped
    by QUEUE, the metrics returned apply to each queue rather than aggregated for all queues. The grouping list is an
    ordered list, with the first item in the list defined as the primary grouping. If no grouping is included in the
    request, the aggregation happens at the instance-level. If you group by CHANNEL, you should include a Channels
    filter. VOICE, CHAT, and TASK chann"""

    current_metrics: list[CurrentMetric] = Field(alias="CurrentMetrics")
    """The metrics to retrieve. Specify the name or metricId, and unit for each metric. The following metrics are
    available. For a description of all the metrics, see Metrics definitions in the Connect Customer Administrator
    Guide. MetricId should be used to reference custom metrics or out of the box metrics as Arn. If using MetricId, the
    limit is 10 MetricId per request. AGENTS_AFTER_CONTACT_WORK Unit: COUNT Name in real-time metrics report: ACW
    AGENTS_AVAILABLE Unit: COUNT Name in real-time metrics report: Available AGENTS_ERROR Unit: COUNT Name in real-time
    metrics report: Error AGENTS_NON_PRODUCT"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results. The token expires after 5 minutes from the time it is created. Subsequent requests
    that use the token must use the same request parameters as the request that generated the token."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    sort_criteria: Optional[list[CurrentMetricSortCriteria]] = Field(default=UNSET, alias="SortCriteria")
    """The way to sort the resulting response based on metrics. You can enter one sort criteria. By default resources
    are sorted based on AGENTS_ONLINE, DESCENDING. The metric collection is sorted based on the input metrics. Note the
    following: Sorting on SLOTS_ACTIVE and SLOTS_AVAILABLE is not supported."""


class MetricsCurrentRequestDict(TypedDict):
    filters: FiltersDict
    groupings: NotRequired[list[GroupingOrStr]]
    current_metrics: list[CurrentMetricDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    sort_criteria: NotRequired[list[CurrentMetricSortCriteriaDict]]
