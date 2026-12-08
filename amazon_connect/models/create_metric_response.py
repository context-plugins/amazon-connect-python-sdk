from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateMetricResponse(SdkBaseModel):
    metric_arn: str = Field(alias="MetricArn")
    """The Amazon Resource Name (ARN) of the metric."""

    metric_id: str = Field(alias="MetricId")
    """The identifier of the metric."""


class CreateMetricResponseDict(TypedDict):
    metric_arn: str
    metric_id: str
