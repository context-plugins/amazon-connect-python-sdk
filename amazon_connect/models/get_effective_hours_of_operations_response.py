from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .effective_hours_of_operations import EffectiveHoursOfOperations, EffectiveHoursOfOperationsDict
from .effective_override_hours import EffectiveOverrideHours, EffectiveOverrideHoursDict


class GetEffectiveHoursOfOperationsResponse(SdkBaseModel):
    effective_hours_of_operation_list: Optional[list[EffectiveHoursOfOperations]] = Field(
        default=UNSET, alias="EffectiveHoursOfOperationList"
    )
    """Information about the effective hours of operations."""

    effective_override_hours_list: Optional[list[EffectiveOverrideHours]] = Field(
        default=UNSET, alias="EffectiveOverrideHoursList"
    )
    """Information about override configurations applied to the base hours of operation to calculate the effective
    hours. For more information about how override types are applied, see Build your list of overrides in the
    Administrator Guide."""

    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """The time zone for the hours of operation."""


class GetEffectiveHoursOfOperationsResponseDict(TypedDict):
    effective_hours_of_operation_list: NotRequired[list[EffectiveHoursOfOperationsDict]]
    effective_override_hours_list: NotRequired[list[EffectiveOverrideHoursDict]]
    time_zone: NotRequired[str]
