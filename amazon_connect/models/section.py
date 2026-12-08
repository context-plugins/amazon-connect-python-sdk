from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_group import FieldGroup, FieldGroupDict


class Section(SdkBaseModel):
    """Exactly one member is set."""

    field_group: Optional[FieldGroup] = Field(default=UNSET, alias="fieldGroup")


class SectionDict(TypedDict):
    field_group: NotRequired[FieldGroupDict]
