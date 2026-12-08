from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_overrides import ConditionOverrides, ConditionOverridesDict
from .enums.dimension_type_before import DimensionTypeBeforeOrStr


class CalculatedAttributeDimension(SdkBaseModel):
    dimension_type: DimensionTypeBeforeOrStr = Field(alias="DimensionType")
    """The action to segment with."""

    values: list[str] = Field(alias="Values")
    """The values to apply the DimensionType with. To reference a calculated attribute or profile attribute as a dynamic
    value, use handlebar notation: {{_profile.ProfileAttributeName}} or
    {{_calculated_attribute.CalculatedAttributeName}}."""

    condition_overrides: Optional[ConditionOverrides] = Field(default=UNSET, alias="ConditionOverrides")


class CalculatedAttributeDimensionDict(TypedDict):
    dimension_type: DimensionTypeBeforeOrStr
    values: list[str]
    condition_overrides: NotRequired[ConditionOverridesDict]
