from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cases_field_value_union import CasesFieldValueUnion, CasesFieldValueUnionDict


class CasesFieldValue(SdkBaseModel):
    id: str
    """Unique identifier of a field."""

    value: CasesFieldValueUnion
    """Exactly one member is set."""


class CasesFieldValueDict(TypedDict):
    id: str
    value: CasesFieldValueUnionDict
