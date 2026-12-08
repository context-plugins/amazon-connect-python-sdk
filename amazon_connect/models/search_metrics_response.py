from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_definition_amazon_connect_service_operations_api import (
    MetricDefinitionAmazonConnectServiceOperationsApi,
    MetricDefinitionAmazonConnectServiceOperationsApiDict,
)


class SearchMetricsResponse(SdkBaseModel):
    metrics: Optional[list[MetricDefinitionAmazonConnectServiceOperationsApi]] = Field(default=UNSET, alias="Metrics")
    """The metrics that matched the search criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The approximate total number of metrics that matched your search criteria."""


class SearchMetricsResponseDict(TypedDict):
    metrics: NotRequired[list[MetricDefinitionAmazonConnectServiceOperationsApiDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
