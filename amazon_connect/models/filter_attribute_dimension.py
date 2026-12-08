from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.dimension_type import DimensionTypeOrStr


class FilterAttributeDimension(SdkBaseModel):
    dimension_type: DimensionTypeOrStr = Field(alias="DimensionType")
    """The action to filter with."""

    values: list[str] = Field(alias="Values")
    """The values to apply the DimensionType on."""


class FilterAttributeDimensionDict(TypedDict):
    dimension_type: DimensionTypeOrStr
    values: list[str]
