from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_primary_value import RecordPrimaryValue, RecordPrimaryValueDict


class ListDataTablePrimaryValuesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    primary_values_list: list[RecordPrimaryValue] = Field(alias="PrimaryValuesList")
    """A list of primary value combinations with their record IDs and modification metadata."""


class ListDataTablePrimaryValuesResponseDict(TypedDict):
    next_token: NotRequired[str]
    primary_values_list: list[RecordPrimaryValueDict]
