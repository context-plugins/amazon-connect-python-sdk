from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_workflows_api import StatusAmazonConnectServiceWorkflowsApiOrStr


class ListWorkflowsItem(SdkBaseModel):
    workflow_type: Literal["APPFLOW_INTEGRATION"] = Field(default="APPFLOW_INTEGRATION", alias="WorkflowType")
    """The type of workflow. The only supported value is APPFLOW_INTEGRATION."""

    workflow_id: str = Field(alias="WorkflowId")
    """Unique identifier for the workflow."""

    status: StatusAmazonConnectServiceWorkflowsApiOrStr = Field(alias="Status")
    """Status of workflow execution."""

    status_description: str = Field(alias="StatusDescription")
    """Description for workflow execution status."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """Creation timestamp for workflow."""

    last_updated_at: RFC3339DateTime = Field(alias="LastUpdatedAt")
    """Last updated timestamp for workflow."""


class ListWorkflowsItemDict(TypedDict):
    workflow_type: Literal["APPFLOW_INTEGRATION"]
    workflow_id: str
    status: StatusAmazonConnectServiceWorkflowsApiOrStr
    status_description: str
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
