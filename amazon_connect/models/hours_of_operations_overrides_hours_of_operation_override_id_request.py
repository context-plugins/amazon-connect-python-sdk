from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.override_type_variant_npoxky import OverrideTypeVariantNpoxkyOrStr
from .hours_of_operation_override_config import HoursOfOperationOverrideConfig, HoursOfOperationOverrideConfigDict
from .recurrence_config import RecurrenceConfig, RecurrenceConfigDict


class HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the hours of operation override."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the hours of operation override."""

    config: Optional[list[HoursOfOperationOverrideConfig]] = Field(default=UNSET, alias="Config")
    """Configuration information for the hours of operation override: day, start time, and end time."""

    effective_from: Optional[str] = Field(default=UNSET, alias="EffectiveFrom")
    """The date from when the hours of operation override would be effective."""

    effective_till: Optional[str] = Field(default=UNSET, alias="EffectiveTill")
    """The date until the hours of operation override is effective."""

    recurrence_config: Optional[RecurrenceConfig] = Field(default=UNSET, alias="RecurrenceConfig")
    override_type: Optional[OverrideTypeVariantNpoxkyOrStr] = Field(default=UNSET, alias="OverrideType")
    """Whether the override will be defined as a standard or as a recurring event. For more information about how
    override types are applied, see Build your list of overrides in the Administrator Guide."""


class HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    config: NotRequired[list[HoursOfOperationOverrideConfigDict]]
    effective_from: NotRequired[str]
    effective_till: NotRequired[str]
    recurrence_config: NotRequired[RecurrenceConfigDict]
    override_type: NotRequired[OverrideTypeVariantNpoxkyOrStr]
