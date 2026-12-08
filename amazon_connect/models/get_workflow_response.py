from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_workflows_api import StatusAmazonConnectServiceWorkflowsApiOrStr
from .enums.workflow_type import WorkflowTypeOrStr
from .workflow_attributes import WorkflowAttributes, WorkflowAttributesDict
from .workflow_metrics import WorkflowMetrics, WorkflowMetricsDict


class GetWorkflowResponse(SdkBaseModel):
    workflow_id: Optional[str] = Field(default=UNSET, alias="WorkflowId")
    """Unique identifier for the workflow."""

    workflow_type: Optional[WorkflowTypeOrStr] = Field(default=UNSET, alias="WorkflowType")
    """The type of workflow. The only supported value is APPFLOW_INTEGRATION."""

    status: Optional[StatusAmazonConnectServiceWorkflowsApiOrStr] = Field(default=UNSET, alias="Status")
    """Status of workflow execution."""

    error_description: Optional[str] = Field(default=UNSET, alias="ErrorDescription")
    """Workflow error messages during execution (if any)."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The timestamp that represents when workflow execution started."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp that represents when workflow execution last updated."""

    attributes: Optional[WorkflowAttributes] = Field(default=UNSET, alias="Attributes")
    metrics: Optional[WorkflowMetrics] = Field(default=UNSET, alias="Metrics")


class GetWorkflowResponseDict(TypedDict):
    workflow_id: NotRequired[str]
    workflow_type: NotRequired[WorkflowTypeOrStr]
    status: NotRequired[StatusAmazonConnectServiceWorkflowsApiOrStr]
    error_description: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    attributes: NotRequired[WorkflowAttributesDict]
    metrics: NotRequired[WorkflowMetricsDict]
