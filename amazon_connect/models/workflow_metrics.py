from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .appflow_integration_workflow_metrics import (
    AppflowIntegrationWorkflowMetrics,
    AppflowIntegrationWorkflowMetricsDict,
)


class WorkflowMetrics(SdkBaseModel):
    appflow_integration: Optional[AppflowIntegrationWorkflowMetrics] = Field(default=UNSET, alias="AppflowIntegration")


class WorkflowMetricsDict(TypedDict):
    appflow_integration: NotRequired[AppflowIntegrationWorkflowMetricsDict]
