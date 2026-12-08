from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cases_field_value_union import CasesFieldValueUnion, CasesFieldValueUnionDict
from .field_identifier_union import FieldIdentifierUnion, FieldIdentifierUnionDict


class FieldValueInput(SdkBaseModel):
    field_identifier: FieldIdentifierUnion = Field(alias="fieldIdentifier")
    """Exactly one member is set."""

    value: CasesFieldValueUnion
    """Exactly one member is set."""


class FieldValueInputDict(TypedDict):
    field_identifier: FieldIdentifierUnionDict
    value: CasesFieldValueUnionDict
