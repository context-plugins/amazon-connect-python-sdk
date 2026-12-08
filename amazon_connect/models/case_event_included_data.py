from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_identifier import FieldIdentifier, FieldIdentifierDict


class CaseEventIncludedData(SdkBaseModel):
    fields: list[FieldIdentifier]
    """List of field identifiers."""


class CaseEventIncludedDataDict(TypedDict):
    fields: list[FieldIdentifierDict]
