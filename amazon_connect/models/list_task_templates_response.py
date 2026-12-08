from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_template_metadata import TaskTemplateMetadata, TaskTemplateMetadataDict


class ListTaskTemplatesResponse(SdkBaseModel):
    task_templates: Optional[list[TaskTemplateMetadata]] = Field(default=UNSET, alias="TaskTemplates")
    """Provides details about a list of task templates belonging to an instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results. This is always returned as a null
    in the response."""


class ListTaskTemplatesResponseDict(TypedDict):
    task_templates: NotRequired[list[TaskTemplateMetadataDict]]
    next_token: NotRequired[str]
