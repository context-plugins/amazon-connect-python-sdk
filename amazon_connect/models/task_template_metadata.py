from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_task_api import StatusAmazonConnectServiceTaskApiOrStr


class TaskTemplateMetadata(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique identifier for the task template."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the task template."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the task template."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the task template."""

    status: Optional[StatusAmazonConnectServiceTaskApiOrStr] = Field(default=UNSET, alias="Status")
    """Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from ACTIVE
    templates. If a template is marked as INACTIVE, then a task that refers to this template cannot be created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when the task template was last modified."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp when the task template was created."""


class TaskTemplateMetadataDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAmazonConnectServiceTaskApiOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
    created_time: NotRequired[RFC3339DateTime]
