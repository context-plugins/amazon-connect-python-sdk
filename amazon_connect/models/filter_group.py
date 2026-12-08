from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_amazon_connect_service_calculated_attributes_api import (
    TypeAmazonConnectServiceCalculatedAttributesApiOrStr,
)
from .filter_dimension import FilterDimension, FilterDimensionDict


class FilterGroup(SdkBaseModel):
    type_: TypeAmazonConnectServiceCalculatedAttributesApiOrStr = Field(alias="Type")
    """The type of logical relationship between the dimensions of the Filter group."""

    dimensions: list[FilterDimension] = Field(alias="Dimensions")
    """Object that holds the attributes to filter on."""


class FilterGroupDict(TypedDict):
    type_: TypeAmazonConnectServiceCalculatedAttributesApiOrStr
    dimensions: list[FilterDimensionDict]
