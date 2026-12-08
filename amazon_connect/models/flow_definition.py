from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_flow_config import SourceFlowConfig, SourceFlowConfigDict
from .task import Task, TaskDict
from .trigger_config import TriggerConfig, TriggerConfigDict


class FlowDefinition(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the flow you want to create."""

    flow_name: str = Field(alias="FlowName")
    """The specified name of the flow. Use underscores (_) or hyphens (-) only. Spaces are not allowed."""

    kms_arn: str = Field(alias="KmsArn")
    """The Amazon Resource Name of the AWS Key Management Service (KMS) key you provide for encryption."""

    source_flow_config: SourceFlowConfig = Field(alias="SourceFlowConfig")
    tasks: list[Task] = Field(alias="Tasks")
    """A list of tasks that Customer Profiles performs while transferring the data in the flow run."""

    trigger_config: TriggerConfig = Field(alias="TriggerConfig")


class FlowDefinitionDict(TypedDict):
    description: NotRequired[str]
    flow_name: str
    kms_arn: str
    source_flow_config: SourceFlowConfigDict
    tasks: list[TaskDict]
    trigger_config: TriggerConfigDict
