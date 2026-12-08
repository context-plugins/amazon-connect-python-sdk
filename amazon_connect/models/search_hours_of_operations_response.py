from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hours_of_operation import HoursOfOperation, HoursOfOperationDict


class SearchHoursOfOperationsResponse(SdkBaseModel):
    hours_of_operations: Optional[list[HoursOfOperation]] = Field(default=UNSET, alias="HoursOfOperations")
    """Information about the hours of operations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of hours of operations which matched your search query."""


class SearchHoursOfOperationsResponseDict(TypedDict):
    hours_of_operations: NotRequired[list[HoursOfOperationDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
