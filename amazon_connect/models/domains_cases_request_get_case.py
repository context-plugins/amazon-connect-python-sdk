from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_identifier import FieldIdentifier, FieldIdentifierDict


class DomainsCasesRequestGetCase(SdkBaseModel):
    fields: list[FieldIdentifier]
    """A list of unique field identifiers."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class DomainsCasesRequestGetCaseDict(TypedDict):
    fields: list[FieldIdentifierDict]
    next_token: NotRequired[str]
