from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hours_of_operation_summary import HoursOfOperationSummary, HoursOfOperationSummaryDict


class ListHoursOfOperationsResponse(SdkBaseModel):
    hours_of_operation_summary_list: Optional[list[HoursOfOperationSummary]] = Field(
        default=UNSET, alias="HoursOfOperationSummaryList"
    )
    """Information about the hours of operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListHoursOfOperationsResponseDict(TypedDict):
    hours_of_operation_summary_list: NotRequired[list[HoursOfOperationSummaryDict]]
    next_token: NotRequired[str]
