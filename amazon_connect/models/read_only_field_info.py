from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_template_field_identifier import TaskTemplateFieldIdentifier, TaskTemplateFieldIdentifierDict


class ReadOnlyFieldInfo(SdkBaseModel):
    id: Optional[TaskTemplateFieldIdentifier] = Field(default=UNSET, alias="Id")


class ReadOnlyFieldInfoDict(TypedDict):
    id: NotRequired[TaskTemplateFieldIdentifierDict]
