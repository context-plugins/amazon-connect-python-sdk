from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_metric_result import ContactMetricResult, ContactMetricResultDict


class GetContactMetricsResponse(SdkBaseModel):
    metric_results: Optional[list[ContactMetricResult]] = Field(default=UNSET, alias="MetricResults")
    """A list of metric results containing the calculated values for each requested metric. Each result includes the
    metric name and its corresponding value. For example, POSITION_IN_QUEUE returns a numeric value representing the
    contact's position in queue, and ESTIMATED_WAIT_TIME returns the predicted wait time in seconds."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier of the contact for which metrics were retrieved. This matches the ContactId provided in the
    request."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the contact for which metrics were retrieved."""


class GetContactMetricsResponseDict(TypedDict):
    metric_results: NotRequired[list[ContactMetricResultDict]]
    id: NotRequired[str]
    arn: NotRequired[str]
