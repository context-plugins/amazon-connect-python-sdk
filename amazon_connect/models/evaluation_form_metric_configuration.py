from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationFormMetricConfiguration(SdkBaseModel):
    metric_type: Literal["BUSINESS_OUTCOME"] = Field(default="BUSINESS_OUTCOME", alias="MetricType")
    """The type of metric. Currently, only BUSINESS_OUTCOME is supported."""

    metric_name: str = Field(alias="MetricName")
    """The name of the metric. Valid values are: SALE_SUCCESS – Sale success. CSAT – Customer satisfaction.
    CHURN_PROPENSITY – Churn propensity. SELF_SERVICE_SUCCESS – Self-service success. PARTIAL_SELF_SERVICE_SUCCESS –
    Partial self-service success."""


class EvaluationFormMetricConfigurationDict(TypedDict):
    metric_type: Literal["BUSINESS_OUTCOME"]
    metric_name: str
