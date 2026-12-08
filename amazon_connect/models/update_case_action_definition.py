from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_value import FieldValue, FieldValueDict


class UpdateCaseActionDefinition(SdkBaseModel):
    fields: list[FieldValue] = Field(alias="Fields")
    """An array of objects with Field ID and Value data."""


class UpdateCaseActionDefinitionDict(TypedDict):
    fields: list[FieldValueDict]
