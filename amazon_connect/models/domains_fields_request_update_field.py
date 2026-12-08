from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_attributes import FieldAttributes, FieldAttributesDict


class DomainsFieldsRequestUpdateField(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the field."""

    description: Optional[str] = UNSET
    """The description of a field."""

    attributes: Optional[FieldAttributes] = UNSET
    """Exactly one member is set."""


class DomainsFieldsRequestUpdateFieldDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    attributes: NotRequired[FieldAttributesDict]
