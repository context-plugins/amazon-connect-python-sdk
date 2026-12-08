from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.dimension_type_profile_type_dimension import DimensionTypeProfileTypeDimensionOrStr
from .enums.value import ValueOrStr


class ProfileTypeDimension(SdkBaseModel):
    dimension_type: DimensionTypeProfileTypeDimensionOrStr = Field(alias="DimensionType")
    """The action to segment on."""

    values: list[ValueOrStr] = Field(alias="Values")
    """The values to apply the DimensionType on."""


class ProfileTypeDimensionDict(TypedDict):
    dimension_type: DimensionTypeProfileTypeDimensionOrStr
    values: list[ValueOrStr]
