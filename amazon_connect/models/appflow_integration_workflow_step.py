from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_operations_api import StatusAmazonConnectServiceOperationsApiOrStr


class AppflowIntegrationWorkflowStep(SdkBaseModel):
    flow_name: str = Field(alias="FlowName")
    """Name of the flow created during execution of workflow step. APPFLOW_INTEGRATION workflow type creates an appflow
    flow during workflow step execution on the customers behalf."""

    status: StatusAmazonConnectServiceOperationsApiOrStr = Field(alias="Status")
    """Workflow step status for APPFLOW_INTEGRATION workflow."""

    execution_message: str = Field(alias="ExecutionMessage")
    """Message indicating execution of workflow step for APPFLOW_INTEGRATION workflow."""

    records_processed: int = Field(alias="RecordsProcessed")
    """Total number of records processed during execution of workflow step for APPFLOW_INTEGRATION workflow."""

    batch_records_start_time: str = Field(alias="BatchRecordsStartTime")
    """Start datetime of records pulled in batch during execution of workflow step for APPFLOW_INTEGRATION workflow."""

    batch_records_end_time: str = Field(alias="BatchRecordsEndTime")
    """End datetime of records pulled in batch during execution of workflow step for APPFLOW_INTEGRATION workflow."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """Creation timestamp of workflow step for APPFLOW_INTEGRATION workflow."""

    last_updated_at: RFC3339DateTime = Field(alias="LastUpdatedAt")
    """Last updated timestamp for workflow step for APPFLOW_INTEGRATION workflow."""


class AppflowIntegrationWorkflowStepDict(TypedDict):
    flow_name: str
    status: StatusAmazonConnectServiceOperationsApiOrStr
    execution_message: str
    records_processed: int
    batch_records_start_time: str
    batch_records_end_time: str
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
