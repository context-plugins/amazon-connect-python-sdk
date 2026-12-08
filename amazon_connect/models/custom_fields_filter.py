from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_filter import FieldFilter, FieldFilterDict


class CustomFieldsFilter(SdkBaseModel):
    """Exactly one member is set."""

    field: Optional[FieldFilter] = UNSET
    """Exactly one member is set."""

    not_: Optional[CustomFieldsFilter] = Field(default=UNSET, alias="not")
    """Exactly one member is set."""

    and_all: Optional[list[CustomFieldsFilter]] = Field(default=UNSET, alias="andAll")
    """Provides "and all" filtering."""

    or_all: Optional[list[CustomFieldsFilter]] = Field(default=UNSET, alias="orAll")
    """Provides "or all" filtering."""


class CustomFieldsFilterDict(TypedDict):
    field: NotRequired[FieldFilterDict]
    not_: NotRequired[CustomFieldsFilterDict]
    and_all: NotRequired[list[CustomFieldsFilterDict]]
    or_all: NotRequired[list[CustomFieldsFilterDict]]
