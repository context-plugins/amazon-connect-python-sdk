from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_item import FieldItem, FieldItemDict


class FieldGroup(SdkBaseModel):
    name: Optional[str] = UNSET
    """Name of the field group."""

    fields: list[FieldItem]
    """Represents an ordered list containing field related information."""


class FieldGroupDict(TypedDict):
    name: NotRequired[str]
    fields: list[FieldItemDict]
