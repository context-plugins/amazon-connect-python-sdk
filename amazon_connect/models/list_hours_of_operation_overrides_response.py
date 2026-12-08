from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .hours_of_operation_override import HoursOfOperationOverride, HoursOfOperationOverrideDict


class ListHoursOfOperationOverridesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    hours_of_operation_override_list: Optional[list[HoursOfOperationOverride]] = Field(
        default=UNSET, alias="HoursOfOperationOverrideList"
    )
    """Information about the hours of operation override."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""


class ListHoursOfOperationOverridesResponseDict(TypedDict):
    next_token: NotRequired[str]
    hours_of_operation_override_list: NotRequired[list[HoursOfOperationOverrideDict]]
    last_modified_region: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
