from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_metric_summary import StatusMetricSummaryOrStr
from .enums.type_metric_summary import TypeMetricSummaryOrStr


class MetricSummary(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the metric."""

    id: str = Field(alias="Id")
    """The identifier of the metric."""

    name: str = Field(alias="Name")
    """The name of the metric."""

    status: StatusMetricSummaryOrStr = Field(alias="Status")
    """The publish status of the metric."""

    type_: TypeMetricSummaryOrStr = Field(alias="Type")
    """The type of the metric."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The region where the metric was last modified."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp of when the metric was last modified."""


class MetricSummaryDict(TypedDict):
    arn: str
    id: str
    name: str
    status: StatusMetricSummaryOrStr
    type_: TypeMetricSummaryOrStr
    last_modified_region: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
