from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .appflow_integration_workflow_step import AppflowIntegrationWorkflowStep, AppflowIntegrationWorkflowStepDict


class WorkflowStepItem(SdkBaseModel):
    appflow_integration: Optional[AppflowIntegrationWorkflowStep] = Field(default=UNSET, alias="AppflowIntegration")


class WorkflowStepItemDict(TypedDict):
    appflow_integration: NotRequired[AppflowIntegrationWorkflowStepDict]
