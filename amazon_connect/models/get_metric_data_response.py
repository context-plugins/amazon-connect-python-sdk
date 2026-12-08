from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .historical_metric_result import HistoricalMetricResult, HistoricalMetricResultDict


class GetMetricDataResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results. The token expires after 5 minutes
    from the time it is created. Subsequent requests that use the token must use the same request parameters as the
    request that generated the token."""

    metric_results: Optional[list[HistoricalMetricResult]] = Field(default=UNSET, alias="MetricResults")
    """Information about the historical metrics. If no grouping is specified, a summary of metric data is returned."""


class GetMetricDataResponseDict(TypedDict):
    next_token: NotRequired[str]
    metric_results: NotRequired[list[HistoricalMetricResultDict]]
