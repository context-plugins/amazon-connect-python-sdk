from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_instance_task_template_request import StatusInstanceTaskTemplateRequestOrStr
from .task_template_constraints import TaskTemplateConstraints, TaskTemplateConstraintsDict
from .task_template_contact_hooks import TaskTemplateContactHooks, TaskTemplateContactHooksDict
from .task_template_defaults import TaskTemplateDefaults, TaskTemplateDefaultsDict
from .task_template_field import TaskTemplateField, TaskTemplateFieldDict


class InstanceTaskTemplateRequestUpdateTaskTemplate(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the task template."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the task template."""

    contact_flow_id: Optional[str] = Field(default=UNSET, alias="ContactFlowId")
    """The identifier of the flow that runs by default when a task is created by referencing this template. Although
    this parameter is marked as optional, the request must contain either a ContactFlowId or a field of type
    QUICK_CONNECT."""

    self_assign_flow_id: Optional[str] = Field(default=UNSET, alias="SelfAssignFlowId")
    """The ContactFlowId for the flow that will be run if this template is used to create a self-assigned task."""

    contact_hooks: Optional[TaskTemplateContactHooks] = Field(default=UNSET, alias="ContactHooks")
    constraints: Optional[TaskTemplateConstraints] = Field(default=UNSET, alias="Constraints")
    defaults: Optional[TaskTemplateDefaults] = Field(default=UNSET, alias="Defaults")
    status: Optional[StatusInstanceTaskTemplateRequestOrStr] = Field(default=UNSET, alias="Status")
    """Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from ACTIVE
    templates. If a template is marked as INACTIVE, then a task that refers to this template cannot be created. Although
    this parameter is marked as optional, the service requires it when calling UpdateTaskTemplate."""

    fields: Optional[list[TaskTemplateField]] = Field(default=UNSET, alias="Fields")
    """Fields that are part of the template. The request must contain exactly one field of type NAME. This field must
    also be listed in the RequiredFields array within the Constraints parameter."""


class InstanceTaskTemplateRequestUpdateTaskTemplateDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    contact_flow_id: NotRequired[str]
    self_assign_flow_id: NotRequired[str]
    contact_hooks: NotRequired[TaskTemplateContactHooksDict]
    constraints: NotRequired[TaskTemplateConstraintsDict]
    defaults: NotRequired[TaskTemplateDefaultsDict]
    status: NotRequired[StatusInstanceTaskTemplateRequestOrStr]
    fields: NotRequired[list[TaskTemplateFieldDict]]
