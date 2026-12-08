from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_workflows_api import StatusAmazonConnectServiceWorkflowsApiOrStr
from .enums.workflow_type import WorkflowTypeOrStr


class DomainsWorkflowsRequest(SdkBaseModel):
    workflow_type: Optional[WorkflowTypeOrStr] = Field(default=UNSET, alias="WorkflowType")
    """The type of workflow. The only supported value is APPFLOW_INTEGRATION."""

    status: Optional[StatusAmazonConnectServiceWorkflowsApiOrStr] = Field(default=UNSET, alias="Status")
    """Status of workflow execution."""

    query_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="QueryStartDate")
    """Retrieve workflows started after timestamp."""

    query_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="QueryEndDate")
    """Retrieve workflows ended after timestamp."""


class DomainsWorkflowsRequestDict(TypedDict):
    workflow_type: NotRequired[WorkflowTypeOrStr]
    status: NotRequired[StatusAmazonConnectServiceWorkflowsApiOrStr]
    query_start_date: NotRequired[RFC3339DateTime]
    query_end_date: NotRequired[RFC3339DateTime]
