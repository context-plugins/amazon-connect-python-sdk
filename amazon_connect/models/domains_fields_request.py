from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_attributes import FieldAttributes, FieldAttributesDict


class DomainsFieldsRequest(SdkBaseModel):
    name: str
    """The name of the field."""

    type_: str = Field(alias="type")
    """Defines the data type, some system constraints, and default display of the field."""

    description: Optional[str] = UNSET
    """The description of the field."""

    attributes: Optional[FieldAttributes] = UNSET
    """Exactly one member is set."""


class DomainsFieldsRequestDict(TypedDict):
    name: str
    type_: str
    description: NotRequired[str]
    attributes: NotRequired[FieldAttributesDict]
