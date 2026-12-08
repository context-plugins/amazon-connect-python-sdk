from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .filter_attribute_dimension import FilterAttributeDimension, FilterAttributeDimensionDict


class FilterDimension(SdkBaseModel):
    attributes: dict[str, FilterAttributeDimension] = Field(alias="Attributes")
    """Is the attribute within the FilterDimension map"""


class FilterDimensionDict(TypedDict):
    attributes: dict[str, FilterAttributeDimensionDict]
