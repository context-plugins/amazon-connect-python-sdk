from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.dimension_type_amazon_connect_service_operations_api import (
    DimensionTypeAmazonConnectServiceOperationsApiOrStr,
)


class ProfileDimension(SdkBaseModel):
    dimension_type: DimensionTypeAmazonConnectServiceOperationsApiOrStr = Field(alias="DimensionType")
    """The action to segment on."""

    values: list[str] = Field(alias="Values")
    """The values to apply the DimensionType on. To reference a calculated attribute or profile attribute as a dynamic
    value, use handlebar notation: {{_profile.ProfileAttributeName}} or
    {{_calculated_attribute.CalculatedAttributeName}}."""


class ProfileDimensionDict(TypedDict):
    dimension_type: DimensionTypeAmazonConnectServiceOperationsApiOrStr
    values: list[str]
