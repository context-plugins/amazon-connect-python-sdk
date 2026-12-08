from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AppflowIntegrationWorkflowMetrics(SdkBaseModel):
    records_processed: int = Field(alias="RecordsProcessed")
    """Number of records processed in APPFLOW_INTEGRATION workflow."""

    steps_completed: int = Field(alias="StepsCompleted")
    """Total steps completed in APPFLOW_INTEGRATION workflow."""

    total_steps: int = Field(alias="TotalSteps")
    """Total steps in APPFLOW_INTEGRATION workflow."""


class AppflowIntegrationWorkflowMetricsDict(TypedDict):
    records_processed: int
    steps_completed: int
    total_steps: int
