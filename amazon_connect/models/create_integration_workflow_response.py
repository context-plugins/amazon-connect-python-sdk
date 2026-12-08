from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateIntegrationWorkflowResponse(SdkBaseModel):
    workflow_id: str = Field(alias="WorkflowId")
    """Unique identifier for the workflow."""

    message: str = Field(alias="Message")
    """A message indicating create request was received."""


class CreateIntegrationWorkflowResponseDict(TypedDict):
    workflow_id: str
    message: str
