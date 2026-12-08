from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_summary import MetricSummary, MetricSummaryDict


class ListMetricsResponse(SdkBaseModel):
    metric_summary_list: list[MetricSummary] = Field(alias="MetricSummaryList")
    """The list of metric summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListMetricsResponseDict(TypedDict):
    metric_summary_list: list[MetricSummaryDict]
    next_token: NotRequired[str]
