from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_dimension import ProfileDimension, ProfileDimensionDict


class AddressDimension(SdkBaseModel):
    city: Optional[ProfileDimension] = Field(default=UNSET, alias="City")
    country: Optional[ProfileDimension] = Field(default=UNSET, alias="Country")
    county: Optional[ProfileDimension] = Field(default=UNSET, alias="County")
    postal_code: Optional[ProfileDimension] = Field(default=UNSET, alias="PostalCode")
    province: Optional[ProfileDimension] = Field(default=UNSET, alias="Province")
    state: Optional[ProfileDimension] = Field(default=UNSET, alias="State")


class AddressDimensionDict(TypedDict):
    city: NotRequired[ProfileDimensionDict]
    country: NotRequired[ProfileDimensionDict]
    county: NotRequired[ProfileDimensionDict]
    postal_code: NotRequired[ProfileDimensionDict]
    province: NotRequired[ProfileDimensionDict]
    state: NotRequired[ProfileDimensionDict]
