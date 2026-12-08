from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_summary import FieldSummary, FieldSummaryDict


class ListFieldsResponse(SdkBaseModel):
    fields: list[FieldSummary]
    """List of detailed field information."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""


class ListFieldsResponseDict(TypedDict):
    fields: list[FieldSummaryDict]
    next_token: NotRequired[str]
