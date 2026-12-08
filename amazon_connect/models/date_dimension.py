from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.dimension_type_date_dimension import DimensionTypeDateDimensionOrStr


class DateDimension(SdkBaseModel):
    dimension_type: DimensionTypeDateDimensionOrStr = Field(alias="DimensionType")
    """The action to segment with."""

    values: list[str] = Field(alias="Values")
    """The values to apply the DimensionType on. To reference a calculated attribute or profile attribute as a dynamic
    value, use handlebar notation: {{_profile.ProfileAttributeName}} or
    {{_calculated_attribute.CalculatedAttributeName}}."""


class DateDimensionDict(TypedDict):
    dimension_type: DimensionTypeDateDimensionOrStr
    values: list[str]
