from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calculated_attribute_dimension import CalculatedAttributeDimension, CalculatedAttributeDimensionDict
from .profile_attributes import ProfileAttributes, ProfileAttributesDict


class Dimension(SdkBaseModel):
    """Exactly one member is set."""

    profile_attributes: Optional[ProfileAttributes] = Field(default=UNSET, alias="ProfileAttributes")
    calculated_attributes: Optional[dict[str, CalculatedAttributeDimension]] = Field(
        default=UNSET, alias="CalculatedAttributes"
    )
    """Object that holds the calculated attributes to segment on."""


class DimensionDict(TypedDict):
    profile_attributes: NotRequired[ProfileAttributesDict]
    calculated_attributes: NotRequired[dict[str, CalculatedAttributeDimensionDict]]
