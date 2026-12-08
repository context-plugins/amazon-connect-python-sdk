from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .filter_v2 import FilterV2, FilterV2Dict
from .interval_details import IntervalDetails, IntervalDetailsDict
from .metric_v2 import MetricV2, MetricV2Dict


class MetricsDataRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource. This includes the instanceId an Connect Customer instance."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The timestamp, in UNIX Epoch time format, at which to start the reporting interval for the retrieval of
    historical metrics data. The time must be before the end time timestamp. The start and end time depends on the
    IntervalPeriod selected. By default the time range between start and end time is 35 days. Historical metrics are
    available for 3 months."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The timestamp, in UNIX Epoch time format, at which to end the reporting interval for the retrieval of historical
    metrics data. The time must be later than the start time timestamp. It cannot be later than the current
    timestamp."""

    interval: Optional[IntervalDetails] = Field(default=UNSET, alias="Interval")
    filters: list[FilterV2] = Field(alias="Filters")
    """Filtering is an operation that selects records that match a set of specified criteria. By narrowing the dataset
    before aggregation, filters ensure that only relevant records are included in the computation. Filter keys The
    following are valid filter keys for a GetMetricDataV2 request: AGENT | AI_AGENT | AI_AGENT_ID | AI_AGENT_NAME |
    AI_AGENT_NAME_VERSION | AI_AGENT_TYPE | AI_PROMPT | AI_PROMPT_ID | AI_PROMPT_NAME | AI_PROMPT_TYPE | AI_TOOL_ID |
    AI_TOOL_NAME | AI_TOOL_TYPE | AI_USE_CASE | AGENT_HIERARCHY_LEVEL_ONE | AGENT_HIERARCHY_LEVEL_TWO |
    AGENT_HIERARCHY_LEVEL_THREE | AGENT_HIERARCHY_LEVEL"""

    groupings: Optional[list[str]] = Field(default=UNSET, alias="Groupings")
    """The grouping applied to the metrics that are returned. For example, when results are grouped by queue, the
    metrics returned are grouped by queue. The values that are returned apply to the metrics for each queue. They are
    not aggregated for all queues. If no grouping is specified, a summary of all metrics is returned. Valid grouping
    keys: AGENT | AI_AGENT | AI_AGENT_ID | AI_AGENT_NAME | AI_AGENT_NAME_VERSION | AI_AGENT_TYPE | AI_PROMPT |
    AI_PROMPT_ID | AI_PROMPT_NAME | AI_PROMPT_NAME_VERSION | AI_PROMPT_TYPE | AI_TOOL_ID | AI_TOOL_NAME | AI_TOOL_TYPE |
    AI_USE_CASE | AGENT_HIERARCHY_LEVEL_ONE |"""

    metrics: list[MetricV2] = Field(alias="Metrics")
    """The metrics to retrieve. Specify the name or metricId, groupings, and filters for each metric. The following
    historical metrics are available. For a description of each metric, see Metrics definition in the Connect Customer
    Administrator Guide. MetricId should be used to reference custom metrics or out of the box metrics as Arn. If using
    MetricId, the limit is 20 MetricId per request. ABANDONMENT_RATE Unit: Percent Valid groupings and filters: Queue,
    Channel, Routing Profile, Agent, Agent Hierarchy, Feature, contact/segmentAttributes/connect:Subtype, Q in Connect
    UI name: Abandonment rate AGEN"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""


class MetricsDataRequestDict(TypedDict):
    resource_arn: str
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    interval: NotRequired[IntervalDetailsDict]
    filters: list[FilterV2Dict]
    groupings: NotRequired[list[str]]
    metrics: list[MetricV2Dict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
