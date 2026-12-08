from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_fields_filter import CustomFieldsFilter, CustomFieldsFilterDict


class CustomFilter(SdkBaseModel):
    fields: Optional[CustomFieldsFilter] = UNSET
    """Exactly one member is set."""


class CustomFilterDict(TypedDict):
    fields: NotRequired[CustomFieldsFilterDict]
