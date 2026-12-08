from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_result_v2 import MetricResultV2, MetricResultV2Dict


class GetMetricDataV2Response(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    metric_results: Optional[list[MetricResultV2]] = Field(default=UNSET, alias="MetricResults")
    """Information about the metrics requested in the API request If no grouping is specified, a summary of metric data
    is returned."""


class GetMetricDataV2ResponseDict(TypedDict):
    next_token: NotRequired[str]
    metric_results: NotRequired[list[MetricResultV2Dict]]
