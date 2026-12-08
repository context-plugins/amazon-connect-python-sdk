from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_identifier import FieldIdentifier, FieldIdentifierDict


class DomainsFieldsBatchRequest(SdkBaseModel):
    fields: list[FieldIdentifier]
    """A list of unique field identifiers."""


class DomainsFieldsBatchRequestDict(TypedDict):
    fields: list[FieldIdentifierDict]
