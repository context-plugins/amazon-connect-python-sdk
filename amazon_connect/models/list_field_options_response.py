from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_option import FieldOption, FieldOptionDict


class ListFieldOptionsResponse(SdkBaseModel):
    options: list[FieldOption]
    """A list of FieldOption objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This is null if there are no more results to return."""


class ListFieldOptionsResponseDict(TypedDict):
    options: list[FieldOptionDict]
    next_token: NotRequired[str]
