from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hours_of_operation import HoursOfOperation, HoursOfOperationDict


class DescribeHoursOfOperationResponse(SdkBaseModel):
    hours_of_operation: Optional[HoursOfOperation] = Field(default=UNSET, alias="HoursOfOperation")


class DescribeHoursOfOperationResponseDict(TypedDict):
    hours_of_operation: NotRequired[HoursOfOperationDict]
