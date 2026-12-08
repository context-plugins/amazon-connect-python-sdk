from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_value import FieldValue, FieldValueDict


class CreateCaseActionDefinition(SdkBaseModel):
    fields: list[FieldValue] = Field(alias="Fields")
    """An array of objects with Field ID and Value data."""

    template_id: str = Field(alias="TemplateId")
    """A unique identifier of a template."""


class CreateCaseActionDefinitionDict(TypedDict):
    fields: list[FieldValueDict]
    template_id: str
