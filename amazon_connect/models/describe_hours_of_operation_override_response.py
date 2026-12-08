from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hours_of_operation_override import HoursOfOperationOverride, HoursOfOperationOverrideDict


class DescribeHoursOfOperationOverrideResponse(SdkBaseModel):
    hours_of_operation_override: Optional[HoursOfOperationOverride] = Field(
        default=UNSET, alias="HoursOfOperationOverride"
    )


class DescribeHoursOfOperationOverrideResponseDict(TypedDict):
    hours_of_operation_override: NotRequired[HoursOfOperationOverrideDict]
