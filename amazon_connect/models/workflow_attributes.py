from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .appflow_integration_workflow_attributes import (
    AppflowIntegrationWorkflowAttributes,
    AppflowIntegrationWorkflowAttributesDict,
)


class WorkflowAttributes(SdkBaseModel):
    appflow_integration: Optional[AppflowIntegrationWorkflowAttributes] = Field(
        default=UNSET, alias="AppflowIntegration"
    )


class WorkflowAttributesDict(TypedDict):
    appflow_integration: NotRequired[AppflowIntegrationWorkflowAttributesDict]
