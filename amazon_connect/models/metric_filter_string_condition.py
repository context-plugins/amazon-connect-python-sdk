from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.comparison_metric_filter_string_condition import ComparisonMetricFilterStringConditionOrStr


class MetricFilterStringCondition(SdkBaseModel):
    comparison: ComparisonMetricFilterStringConditionOrStr = Field(alias="Comparison")
    """The comparison operator. Valid values: MATCHES_ANY (matches any of the specified values) | MATCHES_NONE (matches
    none of the specified values)."""

    values: list[str] = Field(alias="Values")
    """The string values to compare against."""


class MetricFilterStringConditionDict(TypedDict):
    comparison: ComparisonMetricFilterStringConditionOrStr
    values: list[str]
