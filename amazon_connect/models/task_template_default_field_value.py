from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_template_field_identifier import TaskTemplateFieldIdentifier, TaskTemplateFieldIdentifierDict


class TaskTemplateDefaultFieldValue(SdkBaseModel):
    id: Optional[TaskTemplateFieldIdentifier] = Field(default=UNSET, alias="Id")
    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """Default value for the field."""


class TaskTemplateDefaultFieldValueDict(TypedDict):
    id: NotRequired[TaskTemplateFieldIdentifierDict]
    default_value: NotRequired[str]
