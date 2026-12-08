from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .available_filter_amazon_connect_service_operations_api import (
    AvailableFilterAmazonConnectServiceOperationsApi,
    AvailableFilterAmazonConnectServiceOperationsApiDict,
)
from .created_by_info import CreatedByInfo, CreatedByInfoDict
from .enums.creation_method import CreationMethodOrStr
from .enums.positive_trend_indicator import PositiveTrendIndicatorOrStr
from .enums.status_metric_definition import StatusMetricDefinitionOrStr
from .enums.type_metric_definition import TypeMetricDefinitionOrStr
from .enums.unit_integer import UnitIntegerOrStr
from .metric_calculation import MetricCalculation, MetricCalculationDict


class MetricDefinitionAmazonConnectServiceOperationsApi(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the metric. May be qualified with $SAVED or $LATEST."""

    id: str = Field(alias="Id")
    """The identifier of the metric."""

    name: str = Field(alias="Name")
    """The name of the metric."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the metric."""

    metric_calculation: Optional[MetricCalculation] = Field(default=UNSET, alias="MetricCalculation")
    creation_method: Optional[CreationMethodOrStr] = Field(default=UNSET, alias="CreationMethod")
    """The method used to create the metric. Valid values: SERVICE_LEVEL_BUILDER (created with the guided service-level
    experience) | METRIC_BUILDER (created with the free-form metric builder)."""

    status: Optional[StatusMetricDefinitionOrStr] = Field(default=UNSET, alias="Status")
    """The publish status of the metric. Valid values: PUBLISHED | SAVED."""

    type_: TypeMetricDefinitionOrStr = Field(alias="Type")
    """The type of the metric. Valid values: AWS_MANAGED | CUSTOMER_MANAGED."""

    unit: UnitIntegerOrStr = Field(alias="Unit")
    """The display unit for the metric's data."""

    positive_trend_indicator: Optional[PositiveTrendIndicatorOrStr] = Field(
        default=UNSET, alias="PositiveTrendIndicator"
    )
    """How an increase in the metric value should be interpreted. Valid values: POSITIVE, NEUTRAL, NEGATIVE."""

    groupings: list[str] = Field(alias="Groupings")
    """The groupings available for this metric."""

    filters: list[AvailableFilterAmazonConnectServiceOperationsApi] = Field(alias="Filters")
    """The filters applied to the metric."""

    effective_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EffectiveTime")
    """The earliest time that can be queried for this metric."""

    refresh_rate: Optional[int] = Field(default=UNSET, alias="RefreshRate")
    """The minimum interval, in seconds, between data refreshes for this metric."""

    category: str = Field(alias="Category")
    """The category of the metric."""

    supported_stats: Optional[list[str]] = Field(default=UNSET, alias="SupportedStats")
    """The stat aggregations available for this metric."""

    default_stat: Optional[str] = Field(default=UNSET, alias="DefaultStat")
    """The default stat aggregation for the metric."""

    supports_preaggregate_calculation: bool = Field(alias="SupportsPreaggregateCalculation")
    """Specifies whether the metric can be used inside aggregating statistical functions (SUM, AVG, etc.) in custom
    metric calculations."""

    supports_custom_calculation: bool = Field(alias="SupportsCustomCalculation")
    """Specifies whether the metric can be used as a component of custom metrics."""

    primary_event_source: Optional[str] = Field(default=UNSET, alias="PrimaryEventSource")
    """The primary event source for the metric data."""

    primary_event_source_effective_timestamp_type: Optional[str] = Field(
        default=UNSET, alias="PrimaryEventSourceEffectiveTimestampType"
    )
    """The timestamp type that determines where the metric appears on a time series."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp of when the metric was created."""

    created_user: Optional[CreatedByInfo] = Field(default=UNSET, alias="CreatedUser")
    """Exactly one member is set."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The region where the metric was last modified."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp of when the metric was last modified."""

    last_modified_user: Optional[CreatedByInfo] = Field(default=UNSET, alias="LastModifiedUser")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class MetricDefinitionAmazonConnectServiceOperationsApiDict(TypedDict):
    arn: str
    id: str
    name: str
    description: NotRequired[str]
    metric_calculation: NotRequired[MetricCalculationDict]
    creation_method: NotRequired[CreationMethodOrStr]
    status: NotRequired[StatusMetricDefinitionOrStr]
    type_: TypeMetricDefinitionOrStr
    unit: UnitIntegerOrStr
    positive_trend_indicator: NotRequired[PositiveTrendIndicatorOrStr]
    groupings: list[str]
    filters: list[AvailableFilterAmazonConnectServiceOperationsApiDict]
    effective_time: NotRequired[RFC3339DateTime]
    refresh_rate: NotRequired[int]
    category: str
    supported_stats: NotRequired[list[str]]
    default_stat: NotRequired[str]
    supports_preaggregate_calculation: bool
    supports_custom_calculation: bool
    primary_event_source: NotRequired[str]
    primary_event_source_effective_timestamp_type: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    created_user: NotRequired[CreatedByInfoDict]
    last_modified_region: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_user: NotRequired[CreatedByInfoDict]
    tags: NotRequired[dict[str, str]]
