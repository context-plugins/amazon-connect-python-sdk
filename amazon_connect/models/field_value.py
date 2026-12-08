from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_value_union import FieldValueUnion, FieldValueUnionDict


class FieldValue(SdkBaseModel):
    id: str = Field(alias="Id")
    """Unique identifier of a field."""

    value: FieldValueUnion = Field(alias="Value")


class FieldValueDict(TypedDict):
    id: str
    value: FieldValueUnionDict
