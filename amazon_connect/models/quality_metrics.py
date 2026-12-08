from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_quality_metrics import AgentQualityMetrics, AgentQualityMetricsDict
from .customer_quality_metrics import CustomerQualityMetrics, CustomerQualityMetricsDict


class QualityMetrics(SdkBaseModel):
    agent: Optional[AgentQualityMetrics] = Field(default=UNSET, alias="Agent")
    customer: Optional[CustomerQualityMetrics] = Field(default=UNSET, alias="Customer")


class QualityMetricsDict(TypedDict):
    agent: NotRequired[AgentQualityMetricsDict]
    customer: NotRequired[CustomerQualityMetricsDict]
