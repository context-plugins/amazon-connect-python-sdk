from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parent_child_field_options_mapping import ParentChildFieldOptionsMapping, ParentChildFieldOptionsMappingDict


class FieldOptionsCaseRule(SdkBaseModel):
    parent_field_id: Optional[str] = Field(default=UNSET, alias="parentFieldId")
    """The identifier of the parent field that controls options."""

    child_field_id: Optional[str] = Field(default=UNSET, alias="childFieldId")
    """The identifier of the child field whose options are controlled."""

    parent_child_field_options_mappings: list[ParentChildFieldOptionsMapping] = Field(
        alias="parentChildFieldOptionsMappings"
    )
    """A mapping between a parent field option value and child field option values."""


class FieldOptionsCaseRuleDict(TypedDict):
    parent_field_id: NotRequired[str]
    child_field_id: NotRequired[str]
    parent_child_field_options_mappings: list[ParentChildFieldOptionsMappingDict]
