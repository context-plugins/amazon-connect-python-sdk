from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .current_metric_result import CurrentMetricResult, CurrentMetricResultDict


class GetCurrentMetricDataResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results. The token expires after 5 minutes
    from the time it is created. Subsequent requests that use the token must use the same request parameters as the
    request that generated the token."""

    metric_results: Optional[list[CurrentMetricResult]] = Field(default=UNSET, alias="MetricResults")
    """Information about the real-time metrics."""

    data_snapshot_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DataSnapshotTime")
    """The time at which the metrics were retrieved and cached for pagination."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total count of the result, regardless of the current page size."""


class GetCurrentMetricDataResponseDict(TypedDict):
    next_token: NotRequired[str]
    metric_results: NotRequired[list[CurrentMetricResultDict]]
    data_snapshot_time: NotRequired[RFC3339DateTime]
    approximate_total_count: NotRequired[int]
