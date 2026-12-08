from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_operator import ConnectorOperator, ConnectorOperatorDict
from .enums.task_type import TaskTypeOrStr


class Task(SdkBaseModel):
    connector_operator: Optional[ConnectorOperator] = Field(default=UNSET, alias="ConnectorOperator")
    destination_field: Optional[str] = Field(default=UNSET, alias="DestinationField")
    """A field in a destination connector, or a field value against which Amazon AppFlow validates a source field."""

    source_fields: list[str] = Field(alias="SourceFields")
    """The source fields to which a particular task is applied."""

    task_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="TaskProperties")
    """A map used to store task-related information. The service looks for particular information based on the
    TaskType."""

    task_type: TaskTypeOrStr = Field(alias="TaskType")
    """Specifies the particular task implementation that Amazon AppFlow performs."""


class TaskDict(TypedDict):
    connector_operator: NotRequired[ConnectorOperatorDict]
    destination_field: NotRequired[str]
    source_fields: list[str]
    task_properties: NotRequired[dict[str, str]]
    task_type: TaskTypeOrStr
