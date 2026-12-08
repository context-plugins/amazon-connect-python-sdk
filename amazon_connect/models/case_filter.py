from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_filter import FieldFilter, FieldFilterDict
from .tag_filter import TagFilter, TagFilterDict


class CaseFilter(SdkBaseModel):
    """Exactly one member is set."""

    field: Optional[FieldFilter] = UNSET
    """Exactly one member is set."""

    not_: Optional[CaseFilter] = Field(default=UNSET, alias="not")
    """Exactly one member is set."""

    tag: Optional[TagFilter] = UNSET
    """Exactly one member is set."""

    and_all: Optional[list[CaseFilter]] = Field(default=UNSET, alias="andAll")
    """Provides "and all" filtering."""

    or_all: Optional[list[CaseFilter]] = Field(default=UNSET, alias="orAll")
    """Provides "or all" filtering."""


class CaseFilterDict(TypedDict):
    field: NotRequired[FieldFilterDict]
    not_: NotRequired[CaseFilterDict]
    tag: NotRequired[TagFilterDict]
    and_all: NotRequired[list[CaseFilterDict]]
    or_all: NotRequired[list[CaseFilterDict]]
