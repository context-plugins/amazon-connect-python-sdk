from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .hours_of_operations_identifier import HoursOfOperationsIdentifier, HoursOfOperationsIdentifierDict


class ListChildHoursOfOperationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    child_hours_of_operations_summary_list: Optional[list[HoursOfOperationsIdentifier]] = Field(
        default=UNSET, alias="ChildHoursOfOperationsSummaryList"
    )
    """Information about the hours of operation."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ListChildHoursOfOperationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    child_hours_of_operations_summary_list: NotRequired[list[HoursOfOperationsIdentifierDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
