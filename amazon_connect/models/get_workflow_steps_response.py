from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.workflow_type import WorkflowTypeOrStr
from .workflow_step_item import WorkflowStepItem, WorkflowStepItemDict


class GetWorkflowStepsResponse(SdkBaseModel):
    workflow_id: Optional[str] = Field(default=UNSET, alias="WorkflowId")
    """Unique identifier for the workflow."""

    workflow_type: Optional[WorkflowTypeOrStr] = Field(default=UNSET, alias="WorkflowType")
    """The type of workflow. The only supported value is APPFLOW_INTEGRATION."""

    items: Optional[list[WorkflowStepItem]] = Field(default=UNSET, alias="Items")
    """List containing workflow step details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class GetWorkflowStepsResponseDict(TypedDict):
    workflow_id: NotRequired[str]
    workflow_type: NotRequired[WorkflowTypeOrStr]
    items: NotRequired[list[WorkflowStepItemDict]]
    next_token: NotRequired[str]
