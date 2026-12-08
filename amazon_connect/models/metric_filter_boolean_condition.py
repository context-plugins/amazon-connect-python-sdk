from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.comparison_metric_filter_boolean_condition import ComparisonMetricFilterBooleanConditionOrStr


class MetricFilterBooleanCondition(SdkBaseModel):
    comparison: ComparisonMetricFilterBooleanConditionOrStr = Field(alias="Comparison")
    """The comparison operator. Valid values: IS_TRUE (matches when the field is true) | IS_FALSE (matches when the
    field is false)."""


class MetricFilterBooleanConditionDict(TypedDict):
    comparison: ComparisonMetricFilterBooleanConditionOrStr
