from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invisible_field_info import InvisibleFieldInfo, InvisibleFieldInfoDict
from .read_only_field_info import ReadOnlyFieldInfo, ReadOnlyFieldInfoDict
from .required_field_info import RequiredFieldInfo, RequiredFieldInfoDict


class TaskTemplateConstraints(SdkBaseModel):
    required_fields: Optional[list[RequiredFieldInfo]] = Field(default=UNSET, alias="RequiredFields")
    """Lists the fields that are required to be filled by agents."""

    read_only_fields: Optional[list[ReadOnlyFieldInfo]] = Field(default=UNSET, alias="ReadOnlyFields")
    """Lists the fields that are read-only to agents, and cannot be edited."""

    invisible_fields: Optional[list[InvisibleFieldInfo]] = Field(default=UNSET, alias="InvisibleFields")
    """Lists the fields that are invisible to agents."""


class TaskTemplateConstraintsDict(TypedDict):
    required_fields: NotRequired[list[RequiredFieldInfoDict]]
    read_only_fields: NotRequired[list[ReadOnlyFieldInfoDict]]
    invisible_fields: NotRequired[list[InvisibleFieldInfoDict]]
