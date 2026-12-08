from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .metric_definition import MetricDefinition, MetricDefinitionDict


class DescribeMetricResponse(SdkBaseModel):
    metric: MetricDefinition = Field(alias="Metric")


class DescribeMetricResponseDict(TypedDict):
    metric: MetricDefinitionDict
