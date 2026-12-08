from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.override_type import OverrideTypeOrStr
from .hours_of_operation_override_config import HoursOfOperationOverrideConfig, HoursOfOperationOverrideConfigDict
from .recurrence_config import RecurrenceConfig, RecurrenceConfigDict


class HoursOfOperationOverride(SdkBaseModel):
    hours_of_operation_override_id: Optional[str] = Field(default=UNSET, alias="HoursOfOperationOverrideId")
    """The identifier for the hours of operation override."""

    hours_of_operation_id: Optional[str] = Field(default=UNSET, alias="HoursOfOperationId")
    """The identifier for the hours of operation."""

    hours_of_operation_arn: Optional[str] = Field(default=UNSET, alias="HoursOfOperationArn")
    """The Amazon Resource Name (ARN) for the hours of operation."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the hours of operation override."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the hours of operation override."""

    config: Optional[list[HoursOfOperationOverrideConfig]] = Field(default=UNSET, alias="Config")
    """Configuration information for the hours of operation override: day, start time, and end time."""

    effective_from: Optional[str] = Field(default=UNSET, alias="EffectiveFrom")
    """The date from which the hours of operation override would be effective."""

    effective_till: Optional[str] = Field(default=UNSET, alias="EffectiveTill")
    """The date until the hours of operation override is effective."""

    recurrence_config: Optional[RecurrenceConfig] = Field(default=UNSET, alias="RecurrenceConfig")
    override_type: Optional[OverrideTypeOrStr] = Field(default=UNSET, alias="OverrideType")
    """Whether the override will be defined as a standard or as a recurring event."""


class HoursOfOperationOverrideDict(TypedDict):
    hours_of_operation_override_id: NotRequired[str]
    hours_of_operation_id: NotRequired[str]
    hours_of_operation_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    config: NotRequired[list[HoursOfOperationOverrideConfigDict]]
    effective_from: NotRequired[str]
    effective_till: NotRequired[str]
    recurrence_config: NotRequired[RecurrenceConfigDict]
    override_type: NotRequired[OverrideTypeOrStr]
