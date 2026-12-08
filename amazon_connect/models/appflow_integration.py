from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch import Batch, BatchDict
from .flow_definition import FlowDefinition, FlowDefinitionDict


class AppflowIntegration(SdkBaseModel):
    flow_definition: FlowDefinition = Field(alias="FlowDefinition")
    batches: Optional[list[Batch]] = Field(default=UNSET, alias="Batches")
    """Batches in workflow of type APPFLOW_INTEGRATION."""


class AppflowIntegrationDict(TypedDict):
    flow_definition: FlowDefinitionDict
    batches: NotRequired[list[BatchDict]]
