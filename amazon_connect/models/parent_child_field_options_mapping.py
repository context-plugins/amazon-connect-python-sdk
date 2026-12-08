from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParentChildFieldOptionsMapping(SdkBaseModel):
    parent_field_option_value: str = Field(alias="parentFieldOptionValue")
    """The value in the parent field."""

    child_field_option_values: list[str] = Field(alias="childFieldOptionValues")
    """A list of allowed values in the child field."""


class ParentChildFieldOptionsMappingDict(TypedDict):
    parent_field_option_value: str
    child_field_option_values: list[str]
