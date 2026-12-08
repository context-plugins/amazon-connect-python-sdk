from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hours_of_operation_override import HoursOfOperationOverride, HoursOfOperationOverrideDict


class SearchHoursOfOperationOverridesResponse(SdkBaseModel):
    hours_of_operation_overrides: Optional[list[HoursOfOperationOverride]] = Field(
        default=UNSET, alias="HoursOfOperationOverrides"
    )
    """Information about the hours of operations overrides."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of hours of operations which matched your search query."""


class SearchHoursOfOperationOverridesResponseDict(TypedDict):
    hours_of_operation_overrides: NotRequired[list[HoursOfOperationOverrideDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
