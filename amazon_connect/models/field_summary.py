from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_attributes import FieldAttributes, FieldAttributesDict


class FieldSummary(SdkBaseModel):
    field_id: str = Field(alias="fieldId")
    """The unique identifier of a field."""

    field_arn: str = Field(alias="fieldArn")
    """The Amazon Resource Name (ARN) of the field."""

    name: str
    """Name of the field."""

    type_: str = Field(alias="type")
    """The type of a field."""

    namespace: str
    """The namespace of a field."""

    attributes: Optional[FieldAttributes] = UNSET
    """Exactly one member is set."""


class FieldSummaryDict(TypedDict):
    field_id: str
    field_arn: str
    name: str
    type_: str
    namespace: str
    attributes: NotRequired[FieldAttributesDict]
