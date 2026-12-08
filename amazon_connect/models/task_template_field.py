from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_connect_service_task_api import TypeAmazonConnectServiceTaskApiOrStr
from .task_template_field_identifier import TaskTemplateFieldIdentifier, TaskTemplateFieldIdentifierDict


class TaskTemplateField(SdkBaseModel):
    id: TaskTemplateFieldIdentifier = Field(alias="Id")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the field."""

    type_: Optional[TypeAmazonConnectServiceTaskApiOrStr] = Field(default=UNSET, alias="Type")
    """Indicates the type of field."""

    single_select_options: Optional[list[str]] = Field(default=UNSET, alias="SingleSelectOptions")
    """A list of options for a single select field."""


class TaskTemplateFieldDict(TypedDict):
    id: TaskTemplateFieldIdentifierDict
    description: NotRequired[str]
    type_: NotRequired[TypeAmazonConnectServiceTaskApiOrStr]
    single_select_options: NotRequired[list[str]]
