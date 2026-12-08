from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_template_default_field_value import TaskTemplateDefaultFieldValue, TaskTemplateDefaultFieldValueDict


class TaskTemplateDefaults(SdkBaseModel):
    default_field_values: Optional[list[TaskTemplateDefaultFieldValue]] = Field(
        default=UNSET, alias="DefaultFieldValues"
    )
    """Default value for the field."""


class TaskTemplateDefaultsDict(TypedDict):
    default_field_values: NotRequired[list[TaskTemplateDefaultFieldValueDict]]
