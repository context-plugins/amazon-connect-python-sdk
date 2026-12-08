from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_task_api import StatusAmazonConnectServiceTaskApiOrStr
from .task_template_constraints import TaskTemplateConstraints, TaskTemplateConstraintsDict
from .task_template_contact_hooks import TaskTemplateContactHooks, TaskTemplateContactHooksDict
from .task_template_defaults import TaskTemplateDefaults, TaskTemplateDefaultsDict
from .task_template_field import TaskTemplateField, TaskTemplateFieldDict


class GetTaskTemplateResponse(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    id: str = Field(alias="Id")
    """A unique identifier for the task template."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN)."""

    name: str = Field(alias="Name")
    """The name of the task template."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the task template."""

    contact_flow_id: Optional[str] = Field(default=UNSET, alias="ContactFlowId")
    """The identifier of the flow that runs by default when a task is created by referencing this template."""

    self_assign_flow_id: Optional[str] = Field(default=UNSET, alias="SelfAssignFlowId")
    """The ContactFlowId for the flow that will be run if this template is used to create a self-assigned task."""

    contact_hooks: Optional[TaskTemplateContactHooks] = Field(default=UNSET, alias="ContactHooks")
    constraints: Optional[TaskTemplateConstraints] = Field(default=UNSET, alias="Constraints")
    defaults: Optional[TaskTemplateDefaults] = Field(default=UNSET, alias="Defaults")
    fields: Optional[list[TaskTemplateField]] = Field(default=UNSET, alias="Fields")
    """Fields that are part of the template."""

    status: Optional[StatusAmazonConnectServiceTaskApiOrStr] = Field(default=UNSET, alias="Status")
    """Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from ACTIVE
    templates. If a template is marked as INACTIVE, then a task that refers to this template cannot be created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when the task template was last modified."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp when the task template was created."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class GetTaskTemplateResponseDict(TypedDict):
    instance_id: NotRequired[str]
    id: str
    arn: str
    name: str
    description: NotRequired[str]
    contact_flow_id: NotRequired[str]
    self_assign_flow_id: NotRequired[str]
    contact_hooks: NotRequired[TaskTemplateContactHooksDict]
    constraints: NotRequired[TaskTemplateConstraintsDict]
    defaults: NotRequired[TaskTemplateDefaultsDict]
    fields: NotRequired[list[TaskTemplateFieldDict]]
    status: NotRequired[StatusAmazonConnectServiceTaskApiOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
    created_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
